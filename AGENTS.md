# ovos-i2c-detection

A small Python library that detects audio hardware on the I2C bus of a Raspberry Pi class board. PHAL plugins and the Mark 1 control skill import it.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_i2c_detection/__init__.py` | All the detection functions |
| `ovos_i2c_detection/version.py` | Version block that `setup.py` and the release workflows read |
| `setup.py` | Package metadata. It reads `requirements.txt` and `README.md` |
| `requirements.txt` | Runtime dependencies |
| `docs/` | User pages. `docs/check_examples.py` compares them with the source |
| `downstream_report.txt` | Output of `.github/workflows/downstream.yml` |

## Setup

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e .
```

## Checks

The repository has no test suite. `.github/workflows/build_tests.yml` builds a wheel, installs the package and imports it from a folder outside the checkout:

```bash
python setup.py bdist_wheel
pip install .
cd "$RUNNER_TEMP"
python -c "import ovos_i2c_detection; print(ovos_i2c_detection.__file__)"
```

`.github/workflows/license_check.yml` runs the shared license check of `OpenVoiceOS/gh-automations`.

Check the docs after a change to a function or an address:

```bash
python3 docs/check_examples.py
```

## Rules

- Do not edit `ovos_i2c_detection/version.py`. The release workflows write it. `setup.py` reads its `VERSION_` lines.
- Do not edit `downstream_report.txt`. The downstream workflow writes it and commits it to `dev`.
- Add a runtime dependency to `requirements.txt`. `setup.py` takes `install_requires` from that file.
- Keep `README.md` in the root. `setup.py` opens it at build time.
- Open each pull request against `dev`.
- Other repositories import the function names. Search them before you rename or remove one.
