# tkcalc

A simple calculator written in Python with Tkinter. No third-party dependencies.

## Features

- Add, subtract, multiply, divide, percent, negate, backspace, clear
- Exact decimal arithmetic (`0.1 + 0.2 = 0.3`)
- Keyboard support: digits, `+ - * /`, `.`, `%`, `Enter`/`=`, `Backspace`, `Esc`

## Work on it in your browser (GitHub Codespaces)

You don't need to install anything. You can edit and run the app entirely on GitHub.

1. **Make your own copy.** At the top of this page, click **Fork** → **Create fork**.
2. **Turn on the automatic tests.** In your fork, open the **Actions** tab and click **I understand my workflows, go ahead and enable them**. Forks start with this switched off.
3. **Start a codespace.** In your fork, click **Code** → **Codespaces** → **Create codespace on main**. An editor opens in your browser. The first start takes 2–3 minutes while it sets things up.
4. **Open the desktop.** The app window shows up on a virtual desktop in a second browser tab. In the editor, open the **Ports** tab at the bottom and click the globe icon next to port **6080** (labelled *Desktop*). Click **Connect** and type the password `vscode`.
5. **Run the app.** Back in the editor, open the terminal (**☰ menu → Terminal → New Terminal**) and run:

   ```sh
   python -m tkcalc
   ```

   The calculator appears in the desktop tab. To stop it, close the window or press `Ctrl+C` in the terminal. Run the command again after each change to see the new version.
6. **Check your logic.** Run `pytest` in the terminal.
7. **Save your work to GitHub.** Open the **Source Control** panel (the branch icon on the left), type a message, click **Commit**, then **Sync Changes**. Work that you don't commit and push stays only in the codespace.

Free accounts get about 60 hours a month of Codespaces time on the default 2-core machine. The [GitHub Student Developer Pack](https://education.github.com/pack) gives you more. A codespace stops on its own after 30 idle minutes. When you're done, you can stop it yourself at [github.com/codespaces](https://github.com/codespaces). To pick up where you left off, reopen the same codespace from **Code → Codespaces** instead of creating a new one.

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

Python 3.10+ with Tkinter. Tkinter ships with the python.org installers; on other systems:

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
