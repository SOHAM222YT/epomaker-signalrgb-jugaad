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

The HE60 and Alice40 code comments are in Hinglish. Chai ke saath padhein.
