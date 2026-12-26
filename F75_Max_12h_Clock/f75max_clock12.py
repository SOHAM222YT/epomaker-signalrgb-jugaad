"""Shows 12-hour time on the AULA F75 Max screen (Windows, USB-C cable only).

  python f75max_clock12.py             keep the clock in 12-hour time until Ctrl+C
  python f75max_clock12.py --once      set it once and exit
  python f75max_clock12.py --selftest  check the logic without a keyboard

The firmware only has a 24-hour clock, so this sends 3:00 when it is 15:00 and corrects it every hour.
Quit SignalRGB first: it controls the F75 Max lights over the same channel and blocks the clock.
Protocol from github.com/c0deJedi/aula-f75 and VitalyArt/Aula-F75-Max-Driver (MIT).
"""
import ctypes as C
import datetime
import sys
import time
from ctypes import wintypes as W

# Aadhaar card: isi number se F75 Max ko bheed mein pehchaante hain.
DEVICE = "vid_0c45&pid_800a"
COMMAND_PAGE = 0xFF13
last_error = None
POLL_SECONDS = 5  # Har 5 second mein jhaank lo, bilkul padosi aunty jaise.


# ---------- Tiffin packing department ----------
def command(second, b8=0):
    p = bytearray(64)
    p[0], p[1], p[8] = 0x04, second, b8
    return p


def time_payload(now):
    # Asli jugaad: 15 baje ko 3 bana do. Keyboard ko pata bhi nahi chalega.
    p = bytearray(64)
    p[0:4] = bytes([0x00, 0x01, 0x5A, now.year - 2000])
    p[4:9] = bytes([now.month, now.day, now.hour % 12 or 12, now.minute, now.second])
    p[10] = now.isoweekday() % 7  # Sunday = 0, kyunki chhutti ka koi number nahi hota.
    p[62:64] = b"\xaa\x55"
    return p


# ---------- Windows ka sarkari daftar: form bharo, line mein lago ----------
class GUID(C.Structure):
    _fields_ = [("a", W.DWORD), ("b", W.WORD), ("c", W.WORD), ("d", C.c_ubyte * 8)]


class Interface(C.Structure):
    _fields_ = [("size", W.DWORD), ("guid", GUID), ("flags", W.DWORD), ("reserved", C.c_void_p)]


class Caps(C.Structure):
    _fields_ = [("usage", W.USHORT), ("page", W.USHORT), ("rest", W.USHORT * 30)]


hid = C.WinDLL("hid", use_last_error=True)
setupapi = C.WinDLL("setupapi", use_last_error=True)
kernel32 = C.WinDLL("kernel32", use_last_error=True)
P = C.c_void_p
setupapi.SetupDiGetClassDevsW.restype = P
setupapi.SetupDiGetClassDevsW.argtypes = [P, C.c_wchar_p, P, W.DWORD]
setupapi.SetupDiEnumDeviceInterfaces.argtypes = [P, P, P, W.DWORD, P]
setupapi.SetupDiGetDeviceInterfaceDetailW.argtypes = [P, P, P, W.DWORD, P, P]
setupapi.SetupDiDestroyDeviceInfoList.argtypes = [P]
kernel32.CreateFileW.restype = P
kernel32.CreateFileW.argtypes = [C.c_wchar_p, W.DWORD, W.DWORD, P, W.DWORD, W.DWORD, P]
kernel32.CloseHandle.argtypes = [P]
hid.HidD_GetPreparsedData.argtypes = [P, P]
hid.HidP_GetCaps.argtypes = [P, P]
hid.HidD_FreePreparsedData.argtypes = [P]
for _call in (hid.HidD_GetPreparsedData, hid.HidD_SetFeature, hid.HidD_GetFeature):
    _call.restype = C.c_ubyte
for _call in (hid.HidD_SetFeature, hid.HidD_GetFeature):
    _call.argtypes = [P, P, W.ULONG]


def hid_paths():
    guid, item = GUID(), Interface(size=C.sizeof(Interface))
    hid.HidD_GetHidGuid(C.byref(guid))
    devices = setupapi.SetupDiGetClassDevsW(C.byref(guid), None, None, 0x12)  # Sirf jo haazir hain. Absent walon ki proxy nahi chalegi.
    found, index = [], 0
    while setupapi.SetupDiEnumDeviceInterfaces(devices, None, C.byref(guid), index, C.byref(item)):
        index += 1
        need = W.DWORD()
        setupapi.SetupDiGetDeviceInterfaceDetailW(devices, C.byref(item), None, 0, C.byref(need), None)
        detail = C.create_string_buffer(need.value)
        C.cast(detail, C.POINTER(W.DWORD))[0] = 8 if C.sizeof(P) == 8 else 6
        if setupapi.SetupDiGetDeviceInterfaceDetailW(devices, C.byref(item), detail, need, None, None):
            found.append(C.wstring_at(C.addressof(detail) + 4))
    setupapi.SetupDiDestroyDeviceInfoList(devices)
    return found


def open_keyboard():
    # Rishta dhoondo: naam mile, page mile, tabhi baat aage badhegi.
    for path in hid_paths():
        if DEVICE not in path.lower():
            continue
        handle = kernel32.CreateFileW(path, 0xC0000000, 3, None, 3, 0, None)
        if handle == P(-1).value:
            continue
        parsed, caps = P(), Caps()
        if hid.HidD_GetPreparsedData(handle, C.byref(parsed)):
            hid.HidP_GetCaps(parsed, C.byref(caps))
            hid.HidD_FreePreparsedData(parsed)
            if caps.page == COMMAND_PAGE:
                return handle
        kernel32.CloseHandle(handle)
    return None


def exchange(handle, packet, ack=True):
    time.sleep(0.05)  # Keyboard ko har step se pehle chhota sa chai break chahiye.
    if not hid.HidD_SetFeature(handle, (C.c_ubyte * 65)(0, *packet), 65):
        raise OSError(f"sending failed (Windows error {C.get_last_error()})")
    reply = (C.c_ubyte * 65)()
    for _ in range(6):  # "Ho gaya kya? Ab ho gaya kya?" Chhe baar poochenge, phir naraz.
        time.sleep(0.05)
        if not hid.HidD_GetFeature(handle, reply, 65):
            raise OSError(f"no reply (Windows error {C.get_last_error()})")
        if not ack or bytes(reply[1:3]) == bytes(packet[:2]) and reply[4] == 0x01:
            return
    raise OSError(f"keyboard rejected command {packet[1]:02x}")


def busy(handle):
    # Phone engaged hai kya? SignalRGB lagataar baat karta hai, beech mein mat tapko.
    seen, reply = set(), (C.c_ubyte * 65)()
    for _ in range(30):
        if hid.HidD_GetFeature(handle, reply, 65):
            seen.add(bytes(reply))
        time.sleep(0.02)
    return len(seen) > 1


def sync(handle):
    # Chaar step: namaste, kaam batao, time do, dhanyavaad.
    if busy(handle):
        raise OSError("another program is using the keyboard. Quit SignalRGB (tray icon > Quit) and it will work")
    exchange(handle, command(0x18))
    exchange(handle, command(0x28, b8=0x01))
    now = datetime.datetime.now()
    exchange(handle, time_payload(now), ack=False)
    exchange(handle, command(0x02))
    print(f"Clock set to {now:%I:%M:%S} ({now:%H:%M})", flush=True)


# ---------- Picture abhi baaki hai mere dost ----------
def try_sync():
    """True if set, False if the sync failed, None if the keyboard is not on the cable."""
    handle = open_keyboard()
    if handle is None:
        return None
    try:
        sync(handle)
        return True
    except OSError as error:
        global last_error
        if str(error) != last_error:  # Ek hi rona baar baar nahi.
            print(f"Waiting: {error}", flush=True)
        last_error = str(error)
        return False
    finally:
        kernel32.CloseHandle(handle)


def run():
    # Night shift ka chowkidar: har ghante ghanti bajata hai. Jaagte raho!
    print("Keeping the F75 Max on 12-hour time. Press Ctrl+C to stop.", flush=True)
    synced_hour = None
    while True:
        now = datetime.datetime.now()
        hour = (now.date(), now.hour)
        if not any(DEVICE in path.lower() for path in hid_paths()):
            synced_hour = None  # Cable nikli? Wapas lagte hi phir se time set karenge.
        elif hour != synced_hour and try_sync():
            synced_hour = hour
        time.sleep(POLL_SECONDS)


def selftest():
    # Board exam: bina keyboard ke bhi paas hona zaroori hai.
    for hour, shown in {0: 12, 1: 1, 11: 11, 12: 12, 13: 1, 15: 3, 23: 11}.items():
        p = time_payload(datetime.datetime(2026, 12, 27, hour, 4, 5))  # Sunday hai, phir bhi kaam kar rahe hain.
        assert bytes(p[:11]) == bytes([0, 1, 0x5A, 26, 12, 27, shown, 4, 5, 0, 0]), hour
        assert len(p) == 64 and p[62:] == b"\xaa\x55"
    assert bytes(command(0x28, 1)[:9]) == b"\x04\x28\0\0\0\0\0\0\x01"
    print("Self-test passed.")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    elif "--once" in sys.argv:
        result = try_sync()
        if result is None:
            print("F75 Max not found. Connect it with the USB-C cable.")
        sys.exit(0 if result else 1)
    else:
        try:
            run()
        except KeyboardInterrupt:
            pass
