"""Print mesh stats for an STL: bounding box, volume, watertightness,
and a minimum wall thickness estimate.

Research and visualization only. Not for making anything worn in the mouth.

The wall thickness estimate casts a ray from a random point on the surface
along the face normal and measures the distance to the first intersection
with the mesh. For a shell mesh that is the wall thickness; for a solid mesh
it is the minimum distance across the solid. The estimate is the minimum over
the samples, so it is a lower bound on the true minimum thickness.

Usage: python3 pipeline/report.py <in.stl> [--samples N] [--seed S]
"""
import argparse
import sys

import numpy as np
import trimesh


def ray_min_t(origin, direction, triangles, epsilon=1e-3):
    """Smallest t > epsilon where the ray hits any triangle, or None."""
    a = triangles[:, 0, :]
    b = triangles[:, 1, :]
    c = triangles[:, 2, :]
    v1 = b - a
    v2 = c - a
    n = np.cross(v1, v2)
    n_len_sq = np.sum(n * n, axis=1)
    mask = n_len_sq > 1e-18
    if not np.any(mask):
        return None
    a, v1, v2, n, n_len_sq = a[mask], v1[mask], v2[mask], n[mask], n_len_sq[mask]
    t_vec = origin - a
    d_dot_n = np.sum(direction * n, axis=1)
    mask2 = np.abs(d_dot_n) > 1e-12
    if not np.any(mask2):
        return None
    a, v1, v2, n, n_len_sq, t_vec, d_dot_n = (
        a[mask2], v1[mask2], v2[mask2], n[mask2], n_len_sq[mask2], t_vec[mask2], d_dot_n[mask2],
    )
    t_ray = -np.sum(t_vec * n, axis=1) / d_dot_n
    d_cross_v2 = np.cross(direction, v2)
    u = np.sum((t_ray[:, None] * d_cross_v2 + np.cross(t_vec, v2)) * n, axis=1) / n_len_sq
    v = np.sum((t_ray[:, None] * direction - (a - origin) - u[:, None] * v1) * v2, axis=1) / np.sum(v2 * v2, axis=1)
    valid = (t_ray > epsilon) & (u >= -1e-9) & (v >= -1e-9) & (u + v <= 1 + 1e-9)
    if not np.any(valid):
        return None
    return float(t_ray[valid].min())


def wall_thickness_estimate(mesh, samples=200, seed=0, epsilon=1e-3):
    """Estimate the minimum wall thickness in mm.

    Returns (estimate_mm, hits, total). estimate_mm is None when no sample
    ray hit the mesh.
    """
    if len(mesh.faces) == 0:
        return None, 0, 0
    pts, face_idx = mesh.sample(samples, return_index=True, seed=seed)
    normals = mesh.face_normals[face_idx]
    norms = np.linalg.norm(normals, axis=1)
    valid = norms > 0
    pts, normals = pts[valid], normals[valid]
    normals = normals / norms[valid, None]
    triangles = mesh.triangles
    hits = []
    for i in range(len(pts)):
        n = normals[i]
        # Try both directions: the ray must go into the mesh, and the winding
        # of the mesh may be inconsistent, so the face normal may point outward
        # or inward. The direction that hits the mesh is the inward one.
        for d in (-n, n):
            t = ray_min_t(pts[i], d, triangles, epsilon=epsilon)
            if t is not None:
                hits.append(t)
                break
    if not hits:
        return None, 0, len(pts)
    return min(hits), len(hits), len(pts)


def report(path, samples=200, seed=0):
    try:
        mesh = trimesh.load(path, force="mesh")
    except Exception as e:
        sys.exit(f"error: could not load {path}: {e}")
    if len(mesh.faces) == 0:
        sys.exit(f"error: {path} has no faces")

    bounds = mesh.bounds
    extents = mesh.extents
    volume = mesh.volume
    thickness, hits, total = wall_thickness_estimate(mesh, samples=samples, seed=seed)

    print(f"file:            {path}")
    print(f"faces:           {len(mesh.faces)}")
    print(f"vertices:        {len(mesh.vertices)}")
    print(f"bounding box:    min ({bounds[0][0]:.3f}, {bounds[0][1]:.3f}, {bounds[0][2]:.3f})")
    print(f"                 max ({bounds[1][0]:.3f}, {bounds[1][1]:.3f}, {bounds[1][2]:.3f})")
    print(f"extents (mm):    ({extents[0]:.3f}, {extents[1]:.3f}, {extents[2]:.3f})")
    print(f"volume (mm^3):   {abs(volume):.2f}" + (" (normals point inward)" if volume < 0 else ""))
    print(f"surface area:    {mesh.area:.2f} mm^2")
    print(f"watertight:      {mesh.is_watertight}")
    print(f"winding consistent: {mesh.is_winding_consistent}")
    if thickness is None:
        print(f"min wall thickness estimate: no ray hit the mesh ({hits}/{total} samples)")
    else:
        print(f"min wall thickness estimate: {thickness:.3f} mm ({hits}/{total} samples hit)")


def main():
    parser = argparse.ArgumentParser(description="Print mesh stats for an STL.")
    parser.add_argument("stl", help="path to an STL file")
    parser.add_argument("--samples", type=int, default=200,
                        help="number of surface samples for the wall thickness estimate (default: 200)")
    parser.add_argument("--seed", type=int, default=0,
                        help="seed for deterministic sampling (default: 0)")
    args = parser.parse_args()
    report(args.stl, samples=args.samples, seed=args.seed)


if __name__ == "__main__":
    main()
