# Functions

<!-- agent-hint
covers: each detection function, its I2C address or calls, and its return value
source: ovos_i2c_detection/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: identify-a-board.md
-->

This page lists each function of `ovos_i2c_detection`. It says what each function probes and what it returns.

No function takes an argument. Import each one from the package:

```python
from ovos_i2c_detection import is_wm8960

print(is_wm8960())
```

## How an I2C probe works

The function runs `i2cdetect` on I2C bus 1 for one address. For the address `0x2f`, the command starts like this:

```bash
i2cdetect -y -a 1 0x2f 0x2f
```

The function returns `True` when the cell for that address shows the address or `UU`. In all other cases it returns `False`.

`UU` means that a kernel driver holds the address. The probe then returns `True`, and it cannot tell which chip is there.

## I2C probes

| Function | Address | Device |
| :--- | :--- | :--- |
| `is_texas_tas5806` | `0x2f` | Texas Instruments TAS5806 audio amplifier |
| `is_sj201_v6` | `0x04` | Mycroft SJ201 v6 dev kit |
| `is_wm8960` | `0x1a` | WM8960 boards, for example the ReSpeaker 2-mic and the Adafruit 2-mic |
| `is_respeaker_4mic` | `0x3b` | ReSpeaker 4-mic array |
| `is_respeaker_6mic` | `0x35` | ReSpeaker 6-mic array |
| `is_adafruit_amp` | `0x4b` | [Adafruit audio amplifier](https://www.adafruit.com/product/1752) |
| `is_hifiberry_dac_pro` | `0x4d` | [HiFiBerry DAC Pro](https://www.hifiberry.com/shop/boards/dac2-pro/) |

## Combined checks

| Function | Calls | Device and result |
| :--- | :--- | :--- |
| `is_sj201_v10` | `is_texas_tas5806`, `is_sj201_v6` | Mycroft SJ201 v10 production board. `True` when the TAS5806 probe is `True` and the `0x04` probe is `False` |
| `is_mark_1` | `is_wm8960` | Mycroft Mark 1. See the handshake below |

## Mark 1 handshake

`is_mark_1()` identifies the Mark 1 through its serial port.

1. It calls `is_wm8960()`. When the result is `False`, `is_mark_1()` returns `None`.
2. It opens `/dev/ttyAMA0` at 9600 baud, with a read timeout of 5 seconds.
3. It writes the bytes `system.version` to the port.
4. It reads one line. When the line contains `Command`, it reads one more line and returns `True`. If that second line is not empty, the function logs it at debug level as the firmware version.
5. When the line does not contain `Command`, it returns `False`.

When the serial exchange raises an error, the function logs the error and returns `False`.

Because the result can be `None`, test it with `if is_mark_1():`. Do not compare it with `False`.

The function writes to the port on each board that answers at `0x1a`. On a board that is not a Mark 1, the device on `/dev/ttyAMA0` receives those bytes.

---
[← Prev](index.md) · [Home](index.md) · [Next →](identify-a-board.md)
