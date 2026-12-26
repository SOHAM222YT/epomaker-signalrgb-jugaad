# Epomaker SignalRGB Jugaad

Unofficial SignalRGB plugins for Epomaker keyboards, by Techwalatalks. Thanks to Epomaker.

| Keyboard | USB ID | What works |
|---|---|---|
| HE60 | `39AB:9016` | Live per-key sync |
| HE108 | `3151:5030` | Live one-colour sync for the keys, plus a separate colour for the side lights |
| Alice40 | `36B0:3128` | Live left-to-right gradient or one colour |

The HE108 ignored every live per-key command tested on firmware 0x0504, so all its keys share one colour. The Alice40's stock firmware has no per-key control, so ripples and single-key effects won't show properly on it.

## Install

1. Copy the plugin folder you need into `Documents\WhirlwindFX\Plugins`.
2. Connect the keyboard with its USB cable.
3. Fully quit SignalRGB from the tray icon and open it again.

If the HE60's or HE108's lights fight with SignalRGB, close the EPOMAKER Driver and its background service (`iot_manager_rs.exe`).

## Bonus: 12-hour clock for the AULA F75 Max

The F75 Max screen only has a 24-hour clock. This script sends it 12-hour time instead, so 15:00 shows as 3:00. There is no AM/PM.

You need Windows, Python 3 and the USB-C cable (USB ID `0C45:800A`). It doesn't use SignalRGB.

```
python F75_Max_12h_Clock/f75max_clock12.py          # keep it on 12-hour time, Ctrl+C to stop
python F75_Max_12h_Clock/f75max_clock12.py --once   # set it once
```

Keep it running, because the keyboard goes past 12 to 13:00 by itself until the next hourly sync. The time and date come from your PC.

Protocol details from [c0deJedi/aula-f75](https://github.com/c0deJedi/aula-f75) and [VitalyArt/Aula-F75-Max-Driver](https://github.com/VitalyArt/Aula-F75-Max-Driver).

---

The plugin code has funny Hinglish comments. Chai ke saath padhein.
