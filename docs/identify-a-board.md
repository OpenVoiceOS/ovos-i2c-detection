# Identify the board

<!-- agent-hint
covers: the order of the checks, the causes of a wrong result, the i2c_platform file of ovos-i2csound
source: ovos_i2c_detection/__init__.py, docs/functions.md
generated: no
verify: python3 docs/check_examples.py
see: functions.md
-->

Use this page to find which card is on the device. It also explains an unexpected result.

## Example

```python
from ovos_i2c_detection import (
    is_adafruit_amp,
    is_hifiberry_dac_pro,
    is_mark_1,
    is_respeaker_4mic,
    is_respeaker_6mic,
    is_sj201_v6,
    is_texas_tas5806,
    is_wm8960,
)

if is_texas_tas5806():
    board = "SJ201 v6" if is_sj201_v6() else "SJ201 v10"
elif is_mark_1():
    board = "Mark 1"
elif is_respeaker_6mic():
    board = "ReSpeaker 6-mic"
elif is_respeaker_4mic():
    board = "ReSpeaker 4-mic"
elif is_wm8960():
    board = "WM8960 board"
elif is_adafruit_amp():
    board = "Adafruit amplifier"
elif is_hifiberry_dac_pro():
    board = "HiFiBerry DAC Pro"
else:
    board = None

print(board)
```

## Why the order is important

One card can answer at more than one address. The order above uses these rules:

- `is_sj201_v6()` probes only `0x04`. Thus a different device at that address also gives `True`. Probe the TAS5806 amplifier first.
- A Mark 1 also answers at `0x1a`. Call `is_mark_1()` before `is_wm8960()`.
- [ovos-i2csound](https://github.com/OpenVoiceOS/ovos-i2csound) identifies a 6-mic array only when `0x35` and `0x3b` both answer. Call `is_respeaker_6mic()` before `is_respeaker_4mic()`.
- ovos-i2csound sets up a WM8960 2-mic board only when `0x3b` does not answer. Check the microphone arrays before `is_wm8960()`.

## A result is False and the card is present

An I2C probe does not raise an error when `i2cdetect` fails. It returns `False`, and the error text of the command goes to stderr. Check these causes:

- `i2cdetect` is not installed, or it is not on the `PATH`.
- `/dev/i2c-1` does not exist. The `i2c-dev` kernel module makes this file.
- The user of the program has no access to `/dev/i2c-1`.

To see what a probe sees, run the command as the same user. This example is for `is_wm8960()`:

```bash
i2cdetect -y -a 1 0x1a 0x1a
```

`is_mark_1()` also returns `False` when it cannot open `/dev/ttyAMA0`. With the Mark 1 kernel driver, the driver owns the serial port and `/dev/ttyAMA0` does not exist. The example above then prints `WM8960 board` for a Mark 1.

To identify a Mark 1 with this driver, look for the faceplate device in the driver directory. This command prints a path when the driver holds that device:

```bash
ls -d /sys/bus/serial/drivers/mark1-faceplate/serial*-0
```

## The card name from ovos-i2csound

On a system with ovos-i2csound, a program can read the name of the card from a file:

```bash
cat /etc/OpenVoiceOS/i2c_platform
```

ovos-i2csound writes this file at boot. The file is absent when ovos-i2csound finds no supported card. The functions of this package do not read the file.

ovos-i2csound also detects cards that this package has no function for, for example the AIY Voice Bonnet.

---
[← Prev](functions.md) · [Home](index.md)
