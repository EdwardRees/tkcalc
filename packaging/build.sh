#!/bin/sh
# Build a standalone app for the current OS into ./dist (requires: pip install pyinstaller)
set -e
cd "$(dirname "$0")/.."
pyinstaller --noconfirm --windowed --name Calculator --paths src \
  --osx-bundle-identifier io.github.tkcalc.calculator packaging/launcher.py
