<div align="center">

![Epomaker SignalRGB Jugaad](assets/banner.gif)

**SignalRGB plugins for Epomaker keyboards, made by [Techwalatalks](https://techwalatalks.com).**

*Jugaad (noun): a clever fix made from whatever is lying around. See also: this entire repo.*

</div>

> [!IMPORTANT]
> **This is not an official plugin.** It is a personal project by Techwalatalks. It is not made, approved or supported by Epomaker, AULA or SignalRGB. If something goes wrong, please [open an issue here](https://github.com/SOHAM222YT/epomaker-signalrgb-jugaad/issues) and leave their support teams in peace.

> [!NOTE]
> **Disclosure:** Epomaker gave me the HE60, HE108 and Alice40 for review. The AULA F75 Max did not come from them, and I have no connection with AULA.

## What's inside

| Device | USB ID | What you get | Status |
|---|---|---|---|
| **HE60** | `39AB:9016` | Live per-key RGB | Works on the real keyboard |
| **HE108** | `3151:5030` | One live colour for all keys, plus one for the side lights | Works on the real keyboard |
| **Alice40** | `36B0:3128` | Live left-to-right gradient, or one colour | New, feedback welcome |
| **AULA F75 Max** | `0C45:800A` | 12-hour clock script, no SignalRGB needed | 12-hour display seen on the real screen. Needs SignalRGB closed |

*The GIFs below are illustrations, not recordings.*

### HE60: the show-off

![Illustration of every HE60 key showing its own colour](assets/he60.gif)

Every key gets its own colour, about 30 times a second. It knows it's the favourite.

### HE108: the team player

![Illustration of the HE108 with one colour on all keys and another on the sides](assets/he108.gif)

108 keys, one colour, zero arguments. It ignored every live per-key command we tried on firmware 0x0504. The side lights get their own colour, because someone had to be different.

### Alice40: the smooth talker

![Illustration of a rainbow gradient moving across the Alice40](assets/alice40.gif)

The stock firmware has no per-key control, so the plugin steers a built-in gradient to follow your effect. Rainbows look great. Ripples and single-key effects do not. We don't talk about ripples.

By default it always spreads several colours across the keys, even if your effect has only one. Change **Key colours** in the device settings if you'd rather match the effect or use a single colour.

### AULA F75 Max: the clock that hates maths

![Illustration of a keyboard screen changing from 15:04 to 3:04](assets/f75max-clock.gif)

The screen only understands 24-hour time, so the script politely lies to it. There is no AM/PM, so please look out of a window.

## Install a plugin

![Five animated steps: download the ZIP, extract it, copy your keyboard's folder, plug in the USB cable, fully restart SignalRGB](assets/install.gif)

1. Download this repo with **Code > Download ZIP** and extract it.
2. Copy the folder for your keyboard into `Documents\WhirlwindFX\Plugins`.
3. Connect the keyboard with its USB cable. Bluetooth and 2.4 GHz won't work.
4. Fully quit SignalRGB from the tray icon, then open it again.
5. Pick an effect and tell everyone you're being productive.

## Use the F75 Max clock

You need Windows, Python 3 and the USB-C cable.

**Quit SignalRGB first** (tray icon > Quit), and close the AULA driver. SignalRGB controls the F75 Max lights over the same channel as the clock, so the two can't share. If the script finds the keyboard busy, it waits instead of interrupting.

Run these from the repo folder:

```
python F75_Max_12h_Clock/f75max_clock12.py          # keep 12-hour time, Ctrl+C to stop
python F75_Max_12h_Clock/f75max_clock12.py --once   # set it once
```

Leave it running for the best result. The keyboard still counts in 24-hour time and will happily walk from 12:59 to 13:00 without supervision.

## Troubleshooting

| Problem | Try this |
|---|---|
| Keyboard isn't in SignalRGB | Check the cable and the plugin folder, then fully restart SignalRGB |
| HE60 or HE108 lights flicker or fight | Close the EPOMAKER Driver and end `iot_manager_rs.exe` in Task Manager |
| F75 Max script says "another program is using the keyboard" | Quit SignalRGB and leave the script running, it will set the clock by itself |
| Everything on the HE108 is one colour | Working as intended. Sorry. |
| Code comments make no sense | They're in Hinglish. Chai helps. |

## Is it safe?

These tools don't flash firmware. The plugins only send live lighting commands and don't save anything to the keyboard. The clock script only sets the keyboard's date and time. You still use them at your own risk.

## Thank you

- **Epomaker**, for making this possible by sending me the HE60, HE108 and Alice40 for review, publishing QMK source code for many of their boards, and putting this many LEDs within reach of people like us.
- [c0deJedi/aula-f75](https://github.com/c0deJedi/aula-f75) and [VitalyArt/Aula-F75-Max-Driver](https://github.com/VitalyArt/Aula-F75-Max-Driver), for working out how the F75 Max clock is set.
- [SignalRGB](https://signalrgb.com), for supporting custom plugins.

## Licence

[MIT](LICENSE). Use it, change it, share it, just keep the copyright notice. The product photos inside the three plugins belong to Epomaker, are used with Epomaker's permission, and aren't covered by the licence.

<div align="center">

Epomaker, AULA and SignalRGB names belong to their owners. Thanking them here doesn't mean they endorse this.

**Made with jugaad and far too much chai.** ☕

</div>
