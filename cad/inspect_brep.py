"""Exact B-Rep and mesh inspection of OP1_Shell_NEW.stp and vxe-r1-pro-pcb.step."""

import os
import numpy as np
import trimesh
from build123d import import_step, Plane, Axis, Solid, Compound, Shape

UPLOAD_DIR = r"C:/Users/Acer/.gemini/antigravity/brain/7ed88930-af45-4779-be02-b92b0c276c07/.user_uploaded"
PCB_STEP = os.path.join(UPLOAD_DIR, "media_1796389493099_35392d0b.step")
OP1_STEP = os.path.join(UPLOAD_DIR, "media_1796389664331_a093dc64.stp")


def shape_to_trimesh(shape, deflection=0.02):
    """Tessellate a build123d Shape into a trimesh.Trimesh."""
    verts, tris = shape.tessellate(tolerance=deflection)
    arr_v = np.array([[v.X, v.Y, v.Z] for v in verts])
    arr_f = np.array(tris, dtype=np.int64)
    return trimesh.Trimesh(vertices=arr_v, faces=arr_f, process=True)


def main():
    print("Importing OP1_Shell_NEW.stp...")
    op1 = import_step(OP1_STEP)
    op1_solids = op1.solids()
    print(f"OP1 solids count: {len(op1_solids)}")
    for idx, s in enumerate(op1_solids):
        bb = s.bounding_box()
        m = shape_to_trimesh(s, deflection=0.015)
        print(f"  OP1 Solid {idx}: valid={s.is_valid}, watertight={m.is_watertight}, vol={s.volume:.2f} mm^3")
        print(f"    BBox: X=[{bb.min.X:.3f}, {bb.max.X:.3f}], Y=[{bb.min.Y:.3f}, {bb.max.Y:.3f}], Z=[{bb.min.Z:.3f}, {bb.max.Z:.3f}]")
        print(f"    Mesh: X=[{m.bounds[0,0]:.3f}, {m.bounds[1,0]:.3f}], Y=[{m.bounds[0,1]:.3f}, {m.bounds[1,1]:.3f}], Z=[{m.bounds[0,2]:.3f}, {m.bounds[1,2]:.3f}]")

    print("\nImporting vxe-r1-pro-pcb.step...")
    pcb = import_step(PCB_STEP)
    pcb_solids = pcb.solids()
    print(f"PCB solids count: {len(pcb_solids)}")
    for idx, s in enumerate(pcb_solids):
        bb = s.bounding_box()
        label = getattr(s, "label", "")
        print(f"  PCB Solid {idx} ({label}): valid={s.is_valid}, vol={s.volume:.2f}, X=[{bb.min.X:.2f}, {bb.max.X:.2f}], Y=[{bb.min.Y:.2f}, {bb.max.Y:.2f}], Z=[{bb.min.Z:.2f}, {bb.max.Z:.2f}]")

    # Find cylindrical holes on PCB Solid 0 (Circuit Board)
    print("\nInspecting cylindrical faces on PCB Board (Solid 0)...")
    board = max(pcb_solids, key=lambda s: s.volume if (s.bounding_box().max.Z - s.bounding_box().min.Z) < 1.5 and (s.bounding_box().max.Y - s.bounding_box().min.Y) > 50 else 0)
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    from OCP.GeomAbs import GeomAbs_Cylinder

    seen = set()
    for face in board.faces():
        surf = BRepAdaptor_Surface(face.wrapped)
        if surf.GetType() == GeomAbs_Cylinder:
            cyl = surf.Cylinder()
            ax = cyl.Axis()
            loc = ax.Location()
            d = ax.Direction()
            r = cyl.Radius()
            if abs(d.Z()) > 0.9:
                key = (round(loc.X(), 3), round(loc.Y(), 3), round(r, 3))
                if key not in seen:
                    seen.add(key)
                    print(f"  PCB Cylinder: X={loc.X():7.3f}, Y={loc.Y():7.3f}, R={r:6.3f} (D={2*r:6.3f})")

    # Check exact lens & sensor dimensions
    print("\nInspecting PAW3395 Lens (min Z < -2.0) and Switch tops...")
    for idx, s in enumerate(pcb_solids):
        bb = s.bounding_box()
        if bb.min.Z < -3.8:
            print(f"  Lens candidate Solid {idx}: X=[{bb.min.X:.3f}, {bb.max.X:.3f}], Y=[{bb.min.Y:.3f}, {bb.max.Y:.3f}], Z=[{bb.min.Z:.3f}, {bb.max.Z:.3f}]")
        if 7.5 < bb.max.Z < 8.1 and 12 < (bb.max.Y - bb.min.Y) < 14:
            print(f"  L/R Switch Solid {idx}: X=[{bb.min.X:.3f}, {bb.max.X:.3f}], Y=[{bb.min.Y:.3f}, {bb.max.Y:.3f}], Z=[{bb.min.Z:.3f}, {bb.max.Z:.3f}]")
            # find top face Z > 7.7
            m = shape_to_trimesh(s, 0.01)
            top_v = m.vertices[m.vertices[:, 2] > bb.max.Z - 0.15]
            print(f"    Plunger top verts: X=[{top_v[:,0].min():.3f}, {top_v[:,0].max():.3f}], Y=[{top_v[:,1].min():.3f}, {top_v[:,1].max():.3f}], Zmax={top_v[:,2].max():.3f}, center=({(top_v[:,0].min()+top_v[:,0].max())/2:.3f}, {(top_v[:,1].min()+top_v[:,1].max())/2:.3f})")

    # Slice OP1 main body (Solid 0) horizontally and vertically
    op1_body = max(op1_solids, key=lambda s: s.bounding_box().max.Y - s.bounding_box().min.Y)
    m_op1 = shape_to_trimesh(op1_body, deflection=0.015)

    print("\n=== OP1 Body Horizontal Z-Slices (using -X side to avoid side button holes) ===")
    for z_val in [0.5, 1.5, 3.0, 6.2, 6.6, 7.0, 10.0, 15.0]:
        lines = trimesh.intersections.mesh_plane(m_op1, [0, 0, 1], [0, 0, z_val])
        if len(lines) == 0:
            print(f"  Z={z_val:5.2f}: NO INTERSECTION")
            continue
        pts = lines.reshape(-1, 3)
        neg = pts[pts[:, 0] < -1.0]
        if len(neg) == 0:
            print(f"  Z={z_val:5.2f}: only near center")
            continue
        print(f"  Z={z_val:5.2f}: Y=[{pts[:,1].min():6.2f}, {pts[:,1].max():6.2f}], -X_outer={neg[:,0].min():7.3f}, -X_max={neg[:,0].max():7.3f}")
        # Print width profile along Y for Z=6.2 and Z=7.0 (PCB heights)
        if z_val in (6.2, 7.0):
            print(f"    Width (-X outer vs inner) at Z={z_val:.1f} along PCB Y-range (-57..-10 in master, wait: check PCB range):")
            for yq in [-50, -43.5, -37.6, -32, -26, -20, -15.4, -10, 0, 10, 20, 35, 45]:
                sub = neg[np.abs(neg[:, 1] - yq) < 2.0]
                if len(sub):
                    # outer is min X, inner is max X among wall points (filter out inside front/center lips if any)
                    wall = sub[sub[:, 0] < -15.0]
                    if len(wall):
                        print(f"      Y~{yq:5.1f}: -X_outer={wall[:,0].min():7.3f}, -X_inner={wall[:,0].max():7.3f} (wall={wall[:,0].max()-wall[:,0].min():.2f})")

    print("\n=== OP1 Body Vertical Y-Slices (X vs Z on -X side) ===")
    for y_val in [-55.0, -48.0, -43.48, -38.35, -25.27, -15.0, -3.15, 4.01, 20.0, 34.0, 45.0, 55.0]:
        lines = trimesh.intersections.mesh_plane(m_op1, [0, 1, 0], [0, y_val, 0])
        if len(lines) == 0:
            print(f"  Y={y_val:6.2f}: NO INTERSECTION")
            continue
        pts = lines.reshape(-1, 3)
        neg = pts[pts[:, 0] < -0.5]
        print(f"  Y={y_val:6.2f}: X=[{pts[:,0].min():6.2f}, {pts[:,0].max():6.2f}], Z=[{pts[:,2].min():6.2f}, {pts[:,2].max():6.2f}]")

    print("\n=== OP1 Body Centerline X=0 Vertical Slice (Y vs Z) ===")
    lines = trimesh.intersections.mesh_plane(m_op1, [1, 0, 0], [0, 0, 0])
    if len(lines):
        pts = lines.reshape(-1, 3)
        for yq in np.linspace(pts[:, 1].min(), pts[:, 1].max(), 15):
            sub = pts[np.abs(pts[:, 1] - yq) < 2.5]
            if len(sub):
                print(f"  Y~{yq:6.2f}: Z=[{sub[:,2].min():6.2f}, {sub[:,2].max():6.2f}]")

    print("\n=== OP1 Body Lower Rim Profile (min Z per Y bin on -X side) ===")
    ybins = np.linspace(m_op1.bounds[0, 1], m_op1.bounds[1, 1], 25)
    for i in range(len(ybins) - 1):
        sub = m_op1.vertices[(m_op1.vertices[:, 1] >= ybins[i]) & (m_op1.vertices[:, 1] <= ybins[i+1]) & (m_op1.vertices[:, 0] < -0.5)]
        if len(sub):
            idx_min = np.argmin(sub[:, 2])
            p_min = sub[idx_min]
            print(f"  Y=[{ybins[i]:6.2f}..{ybins[i+1]:6.2f}]: minZ={p_min[2]:6.2f} at (X={p_min[0]:6.2f}, Y={p_min[1]:6.2f}), maxZ={sub[:,2].max():6.2f}")

    # Also check trigger solids 1 and 2
    print("\n=== OP1 Triggers (Solid 1 & 2) Underside Z profile at X=±16.85 ===")
    for idx in [1, 2]:
        m_t = shape_to_trimesh(op1_solids[idx], deflection=0.015)
        for yq in [-52, -48, -43.48, -38, -32, -25, -18, -14]:
            sub = m_t.vertices[(np.abs(np.abs(m_t.vertices[:, 0]) - 16.85) < 1.5) & (np.abs(m_t.vertices[:, 1] - yq) < 1.5)]
            if len(sub):
                print(f"  Trigger {idx} at |X|~16.85, Y~{yq:6.2f}: Z=[{sub[:,2].min():6.2f}, {sub[:,2].max():6.2f}]")


if __name__ == "__main__":
    main()
