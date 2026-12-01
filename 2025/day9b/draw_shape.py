from __future__ import annotations

# Manim animation that draws a polygon described by coordinates in input.dat
# Each line in input.dat should contain "x,y" (integers). The path is assumed
# to trace the polygon boundary in order. The animation draws the outline and
# then reveals a light fill.

from pathlib import Path
from typing import List, Tuple

import numpy as np
from manim import BLUE_E, ORIGIN, WHITE, Create, FadeIn, Scene, VMobject, Polygon


def load_points(fname: str | Path = "input.dat") -> List[Tuple[int, int]]:
    p = Path(fname)
    if not p.exists():
        raise FileNotFoundError(f"Could not find {fname!s} in the project root")
    pts: List[Tuple[int, int]] = []
    with p.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            x_str, y_str = line.split(",")
            pts.append((int(x_str), int(y_str)))
    return pts


def to_manim_points(points: List[Tuple[int, int]]) -> np.ndarray:
    # Normalize to start near (0,0)
    arr = np.array(points, dtype=float)
    min_xy = arr.min(axis=0)
    arr -= min_xy

    # Scale to fit nicely into the frame (keep aspect)
    # Manim's default frame is width=14, height=8
    max_xy = arr.max(axis=0)
    w, h = max_xy[0], max_xy[1]
    size = max(w if w > 0 else 1.0, h if h > 0 else 1.0)
    target = 6.0  # target max dimension in scene units
    scale = target / size
    arr *= scale

    # Center around origin
    min_xy2 = arr.min(axis=0)
    max_xy2 = arr.max(axis=0)
    center = (min_xy2 + max_xy2) / 2.0
    arr -= center

    # Convert to Manim 3D points (z=0)
    zeros = np.zeros((arr.shape[0], 1))
    manim_pts = np.concatenate([arr, zeros], axis=1)
    return manim_pts


class DrawPolygon(Scene):
    def construct(self) -> None:
        pts = load_points("input.dat")
        mpts = to_manim_points(pts)

        # Outline as a polyline following the input order
        outline = VMobject()
        outline.set_points_as_corners(mpts)
        outline.set_stroke(WHITE, width=1)

        # Closed polygon with subtle fill
        # Polygon expects 3D points (x, y, z). We already have z=0 in mpts.
        polygon = Polygon(*mpts)
        polygon.set_stroke(WHITE, width=1)
        polygon.set_fill(BLUE_E, opacity=0.25)
        polygon.move_to(ORIGIN)

        self.play(Create(outline, run_time=3))
        # Morph the outline into a filled polygon to reveal the interior
        self.play(FadeIn(polygon, run_time=1.5))
        self.wait(0.5)


# Usage:
#   manim -pql draw_shape.py DrawPolygon
# or for higher quality:
#   manim -p draw_shape.py DrawPolygon
