Advent of Code 2025 Day 9b – Visualization Helpers

This directory contains small helpers to visualize polygonal paths from input.dat:

- draw.py – writes a static path.png using Pillow.
- draw_shape.py – renders a short Manim animation that draws the outline and reveals a filled polygon.

Quick start

1) Create and activate a virtual environment (recommended):
   python3 -m venv .venv
   source .venv/bin/activate

2) Install Python dependencies:
   pip install -r requirements.txt

3) Render the animation (preview quality):
   manim -pql draw_shape.py DrawPolygon

Higher quality:
   manim -p draw_shape.py DrawPolygon

input.dat should contain one x,y integer pair per line.

Fix: "pkg-config is required for building PyAV"

This project does not directly use PyAV (av), and Manim does not require it. If you see this error during pip install, it usually means something in your environment is pulling in av and attempting to build it from source.

Choose one of the following:

- Prefer to avoid building PyAV from source:
  - Force-install a wheel-only build of PyAV (if you truly need it):
    pip install --only-binary=:all: av==12.3.0
  - Or remove/avoid the dependency that brings av if it’s not needed for this project.

- If system packages are acceptable, install the build tools so source builds succeed:
  - macOS (Homebrew):
    brew install pkg-config ffmpeg
  - Ubuntu/Debian:
    sudo apt-get update
    sudo apt-get install -y pkg-config ffmpeg
  - Fedora/RHEL:
    sudo dnf install -y pkgconf-pkg-config ffmpeg

After that, rerun installation:
   pip install -r requirements.txt

Then render again with Manim as shown above.