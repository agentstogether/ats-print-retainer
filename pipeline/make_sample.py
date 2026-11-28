"""Write a synthetic, made-up dental arch mesh for testing the pipeline.

The shape is a curved row of rounded bumps (like teeth) along a U-shaped
arch, roughly the size of an arch (millimeters). It is not a real scan of
anyone. Uses numpy and trimesh, same as the rest of the pipeline.

Usage: python3 pipeline/make_sample.py samples/synthetic_arch.stl
"""
import math
import sys

import numpy as np
import trimesh

ARCH_WIDTH = 50.0    # mm across the open end of the U
ARCH_DEPTH = 40.0    # mm from the open end to the front of the U
BASE_RADIUS = 3.0    # mm, half-width of the arch tube between bumps
BUMP_HEIGHT = 4.0    # mm, extra height at the top of a bump
BUMP_COUNT = 12      # bumps along the arch (like teeth)
ALONG = 120          # rings along the curve
AROUND = 24          # vertices per ring


def arch_curve(t):
    """Point and tangent on the U, t from 0 to 1."""
    x = (t - 0.5) * ARCH_WIDTH
    y = ARCH_DEPTH * (1 - (2 * t - 1) ** 2)
    dx = ARCH_WIDTH
    dy = ARCH_DEPTH * -4 * (2 * t - 1)
    n = math.hypot(dx, dy)
    return np.array([x, y, 0.0]), np.array([dx / n, dy / n, 0.0])


def bump_height(t):
    """Extra height at parameter t: a row of rounded bumps along the arch.

    Bumps near the front of the arch (t ~ 0.5) are taller and narrower;
    bumps near the open ends are shorter and wider, like molars.
    """
    height = 0.0
    for i in range(BUMP_COUNT):
        c = (i + 0.5) / BUMP_COUNT
        frontness = 1.0 - abs(2 * c - 1)   # 1 at the front, 0 at the open ends
        width = 0.05 + 0.02 * (1.0 - frontness)
        peak = BUMP_HEIGHT * (0.5 + 0.5 * frontness)
        d = abs(t - c)
        if d < width:
            height += peak * 0.5 * (1.0 + math.cos(math.pi * d / width))
    return height


def build_mesh():
    ts = np.linspace(0.0, 1.0, ALONG)
    verts = []
    faces = []
    for i, t in enumerate(ts):
        p, tangent = arch_curve(t)
        side = np.array([-tangent[1], tangent[0], 0.0])  # perpendicular in the XY plane
        z_radius = BASE_RADIUS + bump_height(t)
        for j in range(AROUND):
            a = 2 * math.pi * j / AROUND
            v = p + side * (BASE_RADIUS * math.cos(a)) + np.array([0.0, 0.0, z_radius * math.sin(a)])
            verts.append(v)
    for i in range(ALONG - 1):
        for j in range(AROUND):
            k = (j + 1) % AROUND
            a = i * AROUND + j
            b = (i + 1) * AROUND + j
            c = (i + 1) * AROUND + k
            d = i * AROUND + k
            faces.append((a, c, b))
            faces.append((a, d, c))
    # Caps close both ends so the mesh is watertight.
    for ring_index, flip in ((0, True), (ALONG - 1, False)):
        center = np.mean([verts[ring_index * AROUND + j] for j in range(AROUND)], axis=0)
        center_index = len(verts)
        verts.append(center)
        for j in range(AROUND):
            k = (j + 1) % AROUND
            a = ring_index * AROUND + j
            b = ring_index * AROUND + k
            faces.append((center_index, b, a) if flip else (center_index, a, b))
    return trimesh.Trimesh(vertices=np.array(verts), faces=np.array(faces), process=False)


def write_stl(path):
    mesh = build_mesh()
    mesh.export(path)
    return mesh


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: make_sample.py <out.stl>")
    mesh = write_stl(sys.argv[1])
    print(f"wrote {len(mesh.faces)} triangles to {sys.argv[1]}")
