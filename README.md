# ovos-i2c-detection

<!-- agent-hint
covers: what the library detects, how to install it, one example, links to the docs
source: ovos_i2c_detection/__init__.py, setup.py, requirements.txt
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This library tells [OpenVoiceOS](https://github.com/OpenVoiceOS) device code which audio hardware is on a Raspberry Pi class board. Each function checks for one device and returns a result that you can use in an `if`.

It has functions for the Mycroft SJ201 board and the Mark 1. It also has functions for WM8960 boards, ReSpeaker arrays, the TAS5806 and Adafruit amplifiers, and the HiFiBerry DAC Pro.

## Install

The probes use the `i2cdetect` command. On Debian and Raspberry Pi OS, install it with apt:

```bash
sudo apt install i2c-tools
```

Then install the package:

```bash
uv pip install --prerelease=allow ovos-i2c-detection ovos-utils
```

`--prerelease=allow` is necessary because `is_hifiberry_dac_pro` is only in a prerelease. Keep `ovos-utils` in the command: releases 0.0.5 and 0.0.6a2 import it but do not declare it.

## Example

Run this on the device:

```python
from ovos_i2c_detection import is_sj201_v6, is_texas_tas5806

if is_texas_tas5806():
    print("SJ201 v6 dev kit" if is_sj201_v6() else "SJ201 v10 production board")
```

A `False` result can also mean that the probe did not run. See [Identify the board](docs/identify-a-board.md).

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Functions](docs/functions.md) | What each function probes and what it returns |
| [Identify the board](docs/identify-a-board.md) | The order of the checks, and the causes of an unexpected result |
| [OVOS technical manual: i2c sound](https://openvoiceos.github.io/beta-technical-manual/i2c-sound/) | How detection and audio setup work on a Raspberry Pi image |

## Related projects

These projects import this library:

- [ovos-PHAL-plugin-mk1](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-mk1): Mark 1 enclosure plugin
- [ovos-PHAL-plugin-dotstar](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-dotstar): DotStar LED plugin
- [ovos-PHAL-plugin-mk2-v6-fan-control](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-mk2-v6-fan-control): fan control for the Mark 2 v6
- [ovos-skill-mark1-ctrl](https://github.com/OpenVoiceOS/ovos-skill-mark1-ctrl): Mark 1 control skill

[ovos-i2csound](https://github.com/OpenVoiceOS/ovos-i2csound) is a related boot script. It detects the sound card and configures ALSA for it.

## Credits

builderjer wrote this library.

## License

[MIT](LICENSE)
