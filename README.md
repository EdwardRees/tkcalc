# tkcalc

A simple calculator written in Python with Tkinter. No third-party dependencies.

## Features

- Add, subtract, multiply, divide, percent, negate, backspace, clear
- Exact decimal arithmetic (`0.1 + 0.2 = 0.3`)
- Keyboard support: digits, `+ - * /`, `.`, `%`, `Enter`/`=`, `Backspace`, `Esc`

## Requirements

Python 3.9+ with Tkinter. Tkinter ships with the python.org installers; on other systems:

- macOS (Homebrew): `brew install python-tk`
- Debian/Ubuntu: `sudo apt install python3-tk`
- Fedora: `sudo dnf install python3-tkinter`

## Install and run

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

## Releasing

Update `__version__` in `src/tkcalc/__init__.py`, then tag and push:

```sh
git tag v0.1.0 && git push origin v0.1.0
```

The release workflow builds the sdist and wheel and attaches them to a GitHub Release.

## License

MIT
