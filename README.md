# tkcalc

A simple calculator written in Python with Tkinter. No third-party dependencies.

## Features

- Add, subtract, multiply, divide, percent, negate, backspace, clear
- Exact decimal arithmetic (`0.1 + 0.2 = 0.3`)
- Keyboard support: digits, `+ - * /`, `.`, `%`, `Enter`/`=`, `Backspace`, `Esc`

## Download (no Python needed)

Grab the build for your system from the [Releases page](../../releases/latest):

| System | File | How to run |
|---|---|---|
| macOS (Apple Silicon) | `Calculator-macOS-arm64.zip` | Unzip, open `Calculator.app` |
| macOS (Intel) | `Calculator-macOS-intel.zip` | Unzip, open `Calculator.app` |
| Windows | `Calculator-Windows.zip` | Unzip, run `Calculator.exe` |
| Linux | `Calculator-Linux.tar.gz` | Extract, run `Calculator/Calculator` |

The apps are not code-signed, so the OS may warn on first launch:
- **macOS:** right-click `Calculator.app` → Open → Open (or allow it under System Settings → Privacy & Security).
- **Windows:** SmartScreen → More info → Run anyway.

## Run from source (requires Python)

Python 3.9+ with Tkinter. Tkinter ships with the python.org installers; on other systems:

- macOS (Homebrew): `brew install python-tk`
- Debian/Ubuntu: `sudo apt install python3-tk`
- Fedora: `sudo dnf install python3-tkinter`

### Install and run

```sh
pip install .          # or: pip install git+https://github.com/<you>/tkcalc
tkcalc                 # or: python -m tkcalc
```

Or from a release: download the wheel from the Releases page and `pip install tkcalc-*.whl`.

## Development

```sh
pip install -e ".[dev]"
pytest
```

The calculator logic (`src/tkcalc/engine.py`) is independent of the GUI
(`src/tkcalc/app.py`), so tests run without a display.

To build a standalone app locally: `pip install pyinstaller && packaging/build.sh` (output in `dist/`).

## Releasing

Update `__version__` in `src/tkcalc/__init__.py`, then tag and push:

```sh
git tag v0.1.0 && git push origin v0.1.0
```

The release workflow builds standalone apps for macOS (Apple Silicon and Intel), Windows and Linux, plus the sdist and wheel, and attaches them all to a GitHub Release.

## License

MIT
