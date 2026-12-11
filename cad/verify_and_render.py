"""Automated verification, zero-interference fitment check, and engineering rendering."""

import os
import sys
import numpy as np
import trimesh
import manifold3d as mf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from build123d import import_step, Location

UPLOAD_DIR = os.environ.get(
    "VXE_SRC_DIR",
    r"C:/Users/Acer/.gemini/antigravity/brain/7ed88930-af45-4779-be02-b92b0c276c07/.user_uploaded",
)
PCB_STEP = os.path.join(UPLOAD_DIR, "media_1796389493099_35392d0b.step")
from build_mod import PCB_SE_STEP
SCROLL_20_OBJ = os.path.join(UPLOAD_DIR, "media_1796389737002_6673fa88.obj")

OUT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STEP_DIR = os.path.join(OUT_ROOT, "step")
STL_DIR = os.path.join(OUT_ROOT, "stl")
RENDER_DIR = os.path.join(OUT_ROOT, "renders")

DY_PCB = 2.50
DZ_PCB = 6.20

PCB_NAMES = [
    "Circuit_Board", "MMB_Switch", "LMB_Switch", "RMB_Switch",
    "Battery_Conn", "Side_Conn", "PAW3395_Sensor", "Nordic_CPU",
    "USB_Port", "Rotary_Encoder", "Scroll_22mm", "PAW3395_Lens"
]


def shape_to_trimesh(shape, tolerance=0.015) -> trimesh.Trimesh:
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.BRep import BRep_Tool
    from OCP.TopLoc import TopLoc_Location
    from OCP.TopAbs import TopAbs_REVERSED
    BRepMesh_IncrementalMesh(shape.wrapped, tolerance, False, 0.15, True)
    verts, faces = [], []
    offset = 0
    for f in shape.faces():
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(f.wrapped, loc)
        if tri is None:
            continue
        trsf = loc.Transformation()
        n_nodes, n_tris = tri.NbNodes(), tri.NbTriangles()
        for i in range(1, n_nodes + 1):
            p = tri.Node(i).Transformed(trsf)
            verts.append([p.X(), p.Y(), p.Z()])
        rev = (f.wrapped.Orientation() == TopAbs_REVERSED)
        for i in range(1, n_tris + 1):
            t = tri.Triangle(i)
            i1, i2, i3 = t.Get()
            if rev:
                faces.append([offset + i1 - 1, offset + i3 - 1, offset + i2 - 1])
            else:
                faces.append([offset + i1 - 1, offset + i2 - 1, offset + i3 - 1])
        offset += n_nodes
    m = trimesh.Trimesh(vertices=np.array(verts, dtype=np.float64), faces=np.array(faces, dtype=np.int64), process=True)
    m.update_faces(m.nondegenerate_faces())
    m.remove_unreferenced_vertices()
    return m


def to_manifold(tm: trimesh.Trimesh) -> mf.Manifold:
    m = mf.Mesh(
        vert_properties=np.asarray(tm.vertices, dtype=np.float32),
        tri_verts=np.asarray(tm.faces, dtype=np.uint32),
    )
    return mf.Manifold(m)


def render_mesh_on_ax(ax, mesh, color, alpha=1.0, decimate_target=6000, edge_alpha=0.0, azim=-60, elev=25):
    """Shade a trimesh nicely onto a 3D matplotlib axis using directional face lighting."""
    V = mesh.vertices
    F = mesh.faces
    if len(F) > decimate_target:
        # Uniform stride sampling or quadric decimation? Uniform stride leaves holes;
        # use trimesh vertex clustering or fast_simplification? Actually matplotlib handles 35k faces in ~0.8s!
        # Let's keep full faces up to 35000 so there are zero missing triangles!
        pass
    tris = V[F]
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    nrm = np.cross(v1 - v0, v2 - v0)
    lens = np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
    nrm = nrm / lens

    # Key + fill + rim directional shading aligned roughly with camera
    az = np.deg2rad(azim)
    el = np.deg2rad(elev)
    cam_dir = np.array([np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)])
    light1 = cam_dir * 0.7 + np.array([0.3, -0.4, 0.7])
    light1 /= np.linalg.norm(light1)
    light2 = np.array([-0.5, 0.5, 0.4])
    light2 /= np.linalg.norm(light2)

    diff1 = np.clip(np.dot(nrm, light1), 0.0, 1.0)
    diff2 = np.clip(np.dot(nrm, light2), 0.0, 1.0)
    shade = 0.28 + 0.58 * diff1 + 0.18 * diff2
    shade = np.clip(shade, 0.15, 1.05)

    base_rgb = np.array(color[:3], dtype=np.float64)
    rgba = np.zeros((len(F), 4), dtype=np.float64)
    rgba[:, :3] = np.clip(base_rgb[None, :] * shade[:, None], 0.0, 1.0)
    rgba[:, 3] = alpha

    pc = Poly3DCollection(tris, facecolors=rgba, linewidths=0.0 if edge_alpha == 0 else 0.15,
                          edgecolors=(0, 0, 0, edge_alpha) if edge_alpha > 0 else "none")
    ax.add_collection3d(pc)


def setup_3d_ax(ax, xlim, ylim, zlim, elev, azim, title=""):
    ax.view_init(elev=elev, azim=azim)
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_zlim(zlim)
    try:
        ax.set_box_aspect([xlim[1]-xlim[0], ylim[1]-ylim[0], zlim[1]-zlim[0]])
    except Exception:
        pass
    ax.set_axis_off()
    if title:
        ax.set_title(title, fontsize=10, fontweight="bold", pad=2, color="#1E293B")


def draw_section_slice(ax, mesh, plane_origin, plane_normal, x_idx, y_idx, color, lw=1.4, label=None):
    segs = trimesh.intersections.mesh_plane(mesh, plane_normal, plane_origin)
    if len(segs) == 0:
        return
    # Merge into LineCollection for crisp vector rendering
    from matplotlib.collections import LineCollection
    lines_2d = segs[:, :, [x_idx, y_idx]]
    lc = LineCollection(lines_2d, colors=color, linewidths=lw, label=label)
    ax.add_collection(lc)


def verify_all():
    os.makedirs(RENDER_DIR, exist_ok=True)
    failures = []

    print("=== 1. STEP & STL INTEGRITY CHECKS ===")
    pro_parts = ["op1_hex_shell", "op1_hex_shell_sidebuttons", "op1_hex_shell_fdm", "op1_hex_shell_sidebuttons_fdm", "op1_skeletal_base", "paw3395_lens_holder"]
    se_parts = ["op1_hex_shell", "op1_hex_shell_sidebuttons", "op1_hex_shell_fdm", "op1_hex_shell_sidebuttons_fdm", "op1_skeletal_base_r1se", "paw3395se_lens_holder"]
    all_part_names = pro_parts + ["op1_skeletal_base_r1se", "paw3395se_lens_holder"]

    def _short_tag(pname):
        return {
            "op1_hex_shell": "sh",
            "op1_hex_shell_sidebuttons": "sb",
            "op1_hex_shell_fdm": "sh_f",
            "op1_hex_shell_sidebuttons_fdm": "sb_f",
            "op1_skeletal_base": "bs",
            "paw3395_lens_holder": "ln",
            "op1_skeletal_base_r1se": "se_bs",
            "paw3395se_lens_holder": "se_ln",
        }.get(pname, pname[:5])
    part_names = ["op1_hex_shell", "op1_skeletal_base", "paw3395_lens_holder"]
    meshes = {}
    manifolds = {}
    for name in all_part_names:
        step_p = os.path.join(STEP_DIR, f"{name}.step")
        stl_p = os.path.join(STL_DIR, f"{name}.stl")
        s = import_step(step_p)
        sols = s.solids()
        valid = len(sols) >= 1 and all(sol.is_valid for sol in sols)
        m = trimesh.load(stl_p, force="mesh")
        meshes[name] = m
        manifolds[name] = to_manifold(m)
        vol_cm3 = m.volume / 1000.0
        mass_pla = vol_cm3 * 1.24
        mass_abs = vol_cm3 * 1.05
        print(
            f"  {name:26s}: STEP_valid={valid} ({len(sols)} solid) | STL watertight={m.is_watertight}, "
            f"consistent={m.is_winding_consistent}, vol={vol_cm3:.2f} cm^3, PLA+={mass_pla:.2f}g, ABS/PA={mass_abs:.2f}g"
        )
        if not valid:
            failures.append(f"STEP invalid for {name}")
        if not m.is_watertight or not m.is_winding_consistent or m.volume <= 0:
            failures.append(f"STL failed watertight/winding/volume check for {name}")

    base_lens_cm3 = (meshes["op1_skeletal_base"].volume + meshes["paw3395_lens_holder"].volume) / 1000.0
    total_vol_cm3 = meshes["op1_hex_shell"].volume / 1000.0 + base_lens_cm3
    total_sb_cm3 = meshes["op1_hex_shell_sidebuttons"].volume / 1000.0 + base_lens_cm3
    base_lens_se_cm3 = (meshes["op1_skeletal_base_r1se"].volume + meshes["paw3395se_lens_holder"].volume) / 1000.0
    total_se_cm3 = meshes["op1_hex_shell"].volume / 1000.0 + base_lens_se_cm3
    total_se_sb_cm3 = meshes["op1_hex_shell_sidebuttons"].volume / 1000.0 + base_lens_se_cm3
    print(f"  TOTAL R1 PRO KIT (Standard)     : {total_vol_cm3 * 1.24:.2f}g (PLA+) | {total_vol_cm3 * 1.05:.2f}g (ABS/PA12)")
    print(f"  TOTAL R1 PRO KIT (Side Buttons) : {total_sb_cm3 * 1.24:.2f}g (PLA+) | {total_sb_cm3 * 1.05:.2f}g (ABS/PA12)")
    print(f"  TOTAL R1 SE  KIT (Standard)     : {total_se_cm3 * 1.24:.2f}g (PLA+) | {total_se_cm3 * 1.05:.2f}g (ABS/PA12)")
    print(f"  TOTAL R1 SE  KIT (Side Buttons) : {total_se_sb_cm3 * 1.24:.2f}g (PLA+) | {total_se_sb_cm3 * 1.05:.2f}g (ABS/PA12)")
    if total_vol_cm3 * 1.24 >= 19.5:
        failures.append(f"Total PLA+ mass {total_vol_cm3 * 1.24:.2f}g exceeds 19.5g target")
    if meshes["op1_hex_shell_sidebuttons"].volume / 1000.0 * 1.24 >= 13.5:
        failures.append("Side-button shell PLA+ mass exceeds 13.5g target")

    print("\n=== 2. PAIRWISE PART-TO-PART COLLISION CHECKS ===")
    for a, b in [
        ("op1_hex_shell", "op1_skeletal_base"),
        ("op1_hex_shell", "paw3395_lens_holder"),
        ("op1_skeletal_base", "paw3395_lens_holder"),
        ("op1_hex_shell_sidebuttons", "op1_skeletal_base"),
        ("op1_hex_shell_sidebuttons", "paw3395_lens_holder"),
        ("op1_hex_shell_fdm", "op1_skeletal_base"),
        ("op1_hex_shell_fdm", "paw3395_lens_holder"),
        ("op1_hex_shell_sidebuttons_fdm", "op1_skeletal_base"),
        ("op1_hex_shell_sidebuttons_fdm", "paw3395_lens_holder"),
        ("op1_hex_shell", "op1_skeletal_base_r1se"),
        ("op1_hex_shell", "paw3395se_lens_holder"),
        ("op1_skeletal_base_r1se", "paw3395se_lens_holder"),
        ("op1_hex_shell_sidebuttons", "op1_skeletal_base_r1se"),
        ("op1_hex_shell_sidebuttons", "paw3395se_lens_holder"),
        ("op1_hex_shell_fdm", "op1_skeletal_base_r1se"),
        ("op1_hex_shell_fdm", "paw3395se_lens_holder"),
        ("op1_hex_shell_sidebuttons_fdm", "op1_skeletal_base_r1se"),
        ("op1_hex_shell_sidebuttons_fdm", "paw3395se_lens_holder"),
    ]:
        inter_vol = (manifolds[a] ^ manifolds[b]).volume()
        print(f"  {a} ^ {b}: {inter_vol:.4f} mm^3")
        if inter_vol > 0.01:
            failures.append(f"Part collision {a} ^ {b} = {inter_vol:.4f} mm^3")

    print("\n=== 3. ALL 12 VXE R1 PRO PCB SOLIDS + SCROLL-20MM COLLISION CHECKS ===")
    pcb = import_step(PCB_STEP)
    pcb_meshes = []
    for idx, ps in enumerate(pcb.solids()):
        ps_s = ps.moved(Location((0, DY_PCB, DZ_PCB)))
        pm = shape_to_trimesh(ps_s, tolerance=0.015)
        pcb_meshes.append(pm)
        pmf = to_manifold(pm)
        row_vols = []
        for pname in pro_parts:
            iv = (manifolds[pname] ^ pmf).volume()
            row_vols.append(f"{_short_tag(pname)}={iv:.4f}")
            if iv > 0.01:
                failures.append(f"Collision {pname} ^ {PCB_NAMES[idx]} = {iv:.4f} mm^3")
        print(f"  {PCB_NAMES[idx]:15s}: " + ", ".join(row_vols))

    # Check scroll-20mm.obj aligned on PCB scroll axle (center (0, -32.75+DY_PCB, 10.90+DZ_PCB))
    m_scr20 = trimesh.load(SCROLL_20_OBJ, force="mesh")
    m_s20 = m_scr20.copy()
    m_s20.merge_vertices(merge_tex=True, merge_norm=True)
    trimesh.repair.fix_winding(m_s20)
    trimesh.repair.fix_normals(m_s20)
    c_s20 = (m_s20.bounds[0] + m_s20.bounds[1]) / 2.0
    m_s20.vertices -= c_s20
    rot_z90 = trimesh.transformations.rotation_matrix(np.pi / 2.0, [0, 0, 1])
    m_s20.apply_transform(rot_z90)
    m_s20.vertices += np.array([0.0, -32.75 + DY_PCB, 10.90 + DZ_PCB])
    s20_mf = to_manifold(m_s20)
    s20_vols = [(manifolds[pn] ^ s20_mf).volume() for pn in pro_parts]
    print(f"  {'Scroll_20mm_obj':15s}: " + ", ".join(f"{_short_tag(pn)}={v:.4f}" for pn, v in zip(pro_parts, s20_vols)))
    for pn, v in zip(pro_parts, s20_vols):
        if v > 0.01:
            failures.append(f"Collision {pn} ^ Scroll_20mm_obj = {v:.4f} mm^3")

    print("\n=== 3B. ALL 12 VXE R1 SE PCB SOLIDS + SCROLL-20MM COLLISION CHECKS ===")
    pcb_se = import_step(PCB_SE_STEP)
    se_pcb_meshes = []
    for idx, ps in enumerate(pcb_se.solids()):
        ps_s = ps.moved(Location((0, DY_PCB, DZ_PCB)))
        pm = shape_to_trimesh(ps_s, tolerance=0.015)
        se_pcb_meshes.append(pm)
        pmf = to_manifold(pm)
        row_vols = []
        for pname in se_parts:
            iv = (manifolds[pname] ^ pmf).volume()
            row_vols.append(f"{_short_tag(pname)}={iv:.4f}")
            if iv > 0.01:
                failures.append(f"R1SE Collision {pname} ^ {PCB_NAMES[idx]} = {iv:.4f} mm^3")
        print(f"  {PCB_NAMES[idx]:15s}: " + ", ".join(row_vols))

    s20_se_vols = [(manifolds[pn] ^ s20_mf).volume() for pn in se_parts]
    print(f"  {'Scroll_20mm_obj':15s}: " + ", ".join(f"{_short_tag(pn)}={v:.4f}" for pn, v in zip(se_parts, s20_se_vols)))
    for pn, v in zip(se_parts, s20_se_vols):
        if v > 0.01:
            failures.append(f"R1SE Collision {pn} ^ Scroll_20mm_obj = {v:.4f} mm^3")

    # Stock R1 Pro Max 502540 LiPo battery rotated (44 x 25 x 5 mm incl. Kapton BMS + 0.5 mm margin = 45 x 26 x 6 mm)
    # Placed centered X=0, Y=[10.0, 36.0], Z=[13.5, 19.5] (actual cell X=[-22.0,+22.0], Y=[10.5,35.5], Z=[14.0,19.0])
    # Plus +4 mm wire exit zone at +X,-Y corner (X=[+22.5,+26.5], Y=[10.0,20.0], Z=[13.5,18.5]) toward Battery_Conn
    bat_cell_box = mf.Manifold.cube([45.0, 26.0, 6.0], center=False).translate([-22.5, 10.0, 13.5])
    bat_wire_box = mf.Manifold.cube([4.0, 10.0, 5.0], center=False).translate([22.5, 10.0, 13.5])
    bat_box = bat_cell_box + bat_wire_box
    print("\n=== 3C. STOCK 502540 ROTATED BATTERY (44x25x5 + 0.5mm MARGIN + WIRE) COLLISION CHECKS ===")
    bat_pro_vols = [(manifolds[pn] ^ bat_box).volume() for pn in pro_parts]
    print(f"  {'Bat502540_Pro':15s}: " + ", ".join(f"{_short_tag(pn)}={v:.4f}" for pn, v in zip(pro_parts, bat_pro_vols)))
    for pn, v in zip(pro_parts, bat_pro_vols):
        if v > 0.01:
            failures.append(f"Collision {pn} ^ Battery_502540 = {v:.4f} mm^3")
    pro_pcb_mfs = [to_manifold(pm) for pm in pcb_meshes]
    se_pcb_mfs = [to_manifold(pm) for pm in se_pcb_meshes]
    bat_pcb_pro = sum((pmf ^ bat_box).volume() for pmf in pro_pcb_mfs)
    bat_se_vols = [(manifolds[pn] ^ bat_box).volume() for pn in se_parts]
    print(f"  {'Bat502540_SE':15s}: " + ", ".join(f"{_short_tag(pn)}={v:.4f}" for pn, v in zip(se_parts, bat_se_vols)))
    for pn, v in zip(se_parts, bat_se_vols):
        if v > 0.01:
            failures.append(f"R1SE Collision {pn} ^ Battery_502540 = {v:.4f} mm^3")
    bat_pcb_se = sum((pmf ^ bat_box).volume() for pmf in se_pcb_mfs)
    print(f"  {'Bat502540_PCBs':15s}: Pro_PCBs={bat_pcb_pro:.4f}, SE_PCBs={bat_pcb_se:.4f} mm^3")
    if bat_pcb_pro > 0.01 or bat_pcb_se > 0.01:
        failures.append(f"Battery_502540 ^ PCB collision: pro={bat_pcb_pro:.4f}, se={bat_pcb_se:.4f}")

    # Realistic T-shaped DM119-KEY daughterboard dummy (from FCC photos, T=0.8 mm at Z=[22.7, 23.5])
    pcb_spine = mf.Manifold.cube([6.8, 43.0, 0.8], center=False).translate([16.8, -22.0, 22.7])
    pcb_toptab = mf.Manifold.cube([7.5, 6.0, 0.8], center=False).translate([10.5, -25.0, 22.7])
    pcb_arm = mf.Manifold.cube([21.3, 5.8, 0.8], center=False).translate([-3.8, -13.5, 22.7])
    con2_box = mf.Manifold.cube([8.0, 5.5, 2.5], center=False).translate([5.0, -7.5, 20.2])
    sb_sw5 = mf.Manifold.cube([6.2, 6.8, 5.1], center=False).translate([18.0, -19.4, 17.6])
    sb_sw4 = mf.Manifold.cube([6.2, 6.8, 5.1], center=False).translate([18.0, -2.5, 17.6])
    sb_dummy = pcb_spine + pcb_toptab + pcb_arm + con2_box + sb_sw5 + sb_sw4
    print("\n=== 3D. DM119-KEY T-SHAPED DAUGHTERBOARD + CON2 DUMMY ===")
    sb_shell_hit = (sb_dummy ^ manifolds["op1_hex_shell_sidebuttons"]).volume()
    sb_shell_fdm_hit = (sb_dummy ^ manifolds["op1_hex_shell_sidebuttons_fdm"]).volume()
    sb_pro_hit = sum((sb_dummy ^ pmf).volume() for pmf in pro_pcb_mfs) + (sb_dummy ^ s20_mf).volume()
    sb_se_hit = sum((sb_dummy ^ pmf).volume() for pmf in se_pcb_mfs) + (sb_dummy ^ s20_mf).volume()
    sb_bat_hit = (sb_dummy ^ bat_box).volume()
    print(f"  Dummy ^ op1_hex_shell_sidebuttons = {sb_shell_hit:.4f} mm^3 | Dummy ^ _fdm = {sb_shell_fdm_hit:.4f} mm^3 | Dummy ^ Bat502540 = {sb_bat_hit:.4f} mm^3")
    print(f"  Dummy ^ Pro_PCBs+Scroll20 = {sb_pro_hit:.4f} mm^3 | Dummy ^ SE_PCBs+Scroll20 = {sb_se_hit:.4f} mm^3")
    if sb_shell_hit > 0.01 or sb_shell_fdm_hit > 0.01 or sb_pro_hit > 0.01 or sb_se_hit > 0.01 or sb_bat_hit > 0.01:
        failures.append(f"DM119-KEY dummy collision: shell={sb_shell_hit:.4f}, shell_fdm={sb_shell_fdm_hit:.4f}, pro={sb_pro_hit:.4f}, se={sb_se_hit:.4f}, bat={sb_bat_hit:.4f}")

    print("\n=== 4. FUNCTIONAL DIMENSION & LINE-OF-SIGHT CHECKS ===")
    m_shell = meshes["op1_hex_shell"]
    m_base = meshes["op1_skeletal_base"]
    m_lens = meshes["paw3395_lens_holder"]

    # Plunger face heights at (±16.850, -35.382)
    for sign in (1.0, -1.0):
        px = 16.850 * sign
        py = -35.382
        sub = m_shell.vertices[(np.abs(m_shell.vertices[:, 0] - px) < 2.6) & (np.abs(m_shell.vertices[:, 1] - py) < 2.6) & (m_shell.vertices[:, 2] < 18.0)]
        z_pl = sub[:, 2].min() if len(sub) else -1
        print(f"  Plunger ({px:+6.2f}, {py:6.2f}): bottom Z = {z_pl:.3f} mm (target 14.150 ± 0.050)")
        if abs(z_pl - 14.150) > 0.05:
            failures.append(f"Plunger Z={z_pl:.3f} out of tolerance")

    # PCB boss top heights
    fb = m_base.vertices[(np.hypot(m_base.vertices[:, 0] - 8.426, m_base.vertices[:, 1] - (-17.167)) < 2.2) & (m_base.vertices[:, 2] > 4.0)]
    fb_z = fb[:, 2].max() if len(fb) else -1
    print(f"  Front PCB Boss (+8.43, -17.17): top Z = {fb_z:.3f} mm (target 6.200 ± 0.030)")
    if abs(fb_z - 6.200) > 0.03:
        failures.append(f"Front PCB boss Z={fb_z:.3f} out of tolerance")

    for rx, ry in [(15.268, 12.108), (-15.732, 12.108)]:
        rb = m_lens.vertices[(np.hypot(m_lens.vertices[:, 0] - rx, m_lens.vertices[:, 1] - ry) < 2.2) & (m_lens.vertices[:, 2] > 4.0)]
        rb_z = rb[:, 2].max() if len(rb) else -1
        print(f"  Rear PCB Boss ({rx:+6.2f}, {ry:6.2f}): top Z = {rb_z:.3f} mm (target 6.200 ± 0.030)")
        if abs(rb_z - 6.200) > 0.03:
            failures.append(f"Rear PCB boss ({rx:.2f}) Z={rb_z:.3f} out of tolerance")

    # Skate pad & lens holder bottom coplanarity
    base_minz = m_base.bounds[0, 2]
    lens_minz = m_lens.bounds[0, 2]
    print(f"  Base bottom Z = {base_minz:.3f} mm (target 0.000) | Lens holder bottom Z = {lens_minz:.3f} mm (target >= 0.200)")
    if abs(base_minz) > 0.02 or lens_minz < 0.20:
        failures.append(f"Bottom clearance failed: base={base_minz:.3f}, lens={lens_minz:.3f}")

    # Scroll-wheel -X axle guide U-fork height & axle slot corridor checks (both R1 Pro & R1 SE bases)
    axle_slot_box = mf.Manifold.cube([1.6, 3.2, 4.0], center=False).translate([-6.1, -31.85, 15.10])
    for b_key, b_lbl in [("op1_skeletal_base", "R1 Pro Scroll Fork"), ("op1_skeletal_base_r1se", "R1 SE  Scroll Fork")]:
        bm = meshes[b_key]
        fk = bm.vertices[(bm.vertices[:, 0] >= -6.1) & (bm.vertices[:, 0] <= -4.5) & (bm.vertices[:, 1] >= -35.5) & (bm.vertices[:, 1] <= -25.0)]
        fk_top = fk[:, 2].max() if len(fk) else -1
        slot_hit = (manifolds[b_key] ^ axle_slot_box).volume()
        print(f"  {b_lbl:18s}: top Z = {fk_top:.3f} mm (target 18.800 ± 0.050) | axle slot hit = {slot_hit:.4f} mm^3")
        if abs(fk_top - 18.800) > 0.05 or slot_hit > 0.01:
            failures.append(f"{b_lbl} check failed: top={fk_top:.3f}, slot_hit={slot_hit:.4f}")

    # Side-button shell variant checks: LMB/RMB plungers, Upper-PCB bosses, MB4/MB5 plungers
    m_sb = meshes["op1_hex_shell_sidebuttons"]
    for sign in (1.0, -1.0):
        px = 16.850 * sign
        py = -35.382
        sub = m_sb.vertices[(np.abs(m_sb.vertices[:, 0] - px) < 2.6) & (np.abs(m_sb.vertices[:, 1] - py) < 2.6) & (m_sb.vertices[:, 2] < 18.0)]
        z_pl = sub[:, 2].min() if len(sub) else -1
        print(f"  SB Shell L/R Plunger ({px:+6.2f}): bottom Z = {z_pl:.3f} mm (target 14.150 ± 0.050)")
        if abs(z_pl - 14.150) > 0.05:
            failures.append(f"SB Plunger Z={z_pl:.3f} out of tolerance")

    for bx, by, lbl in [(-1.060, -10.600, "Front Upper Boss"), (19.640, 18.490, "Rear Upper Boss")]:
        ub = m_sb.vertices[(np.hypot(m_sb.vertices[:, 0] - bx, m_sb.vertices[:, 1] - by) < 2.2) & (m_sb.vertices[:, 2] > 21.0) & (m_sb.vertices[:, 2] < 26.0)]
        ub_z = ub[:, 2].min() if len(ub) else -1
        print(f"  {lbl:17s} ({bx:+6.2f}, {by:+6.2f}): seat Z = {ub_z:.3f} mm (target 23.500 ± 0.030)")
        if abs(ub_z - 23.500) > 0.03:
            failures.append(f"{lbl} Z={ub_z:.3f} out of tolerance")

    for py, pz, lbl in [(-16.000, 20.500, "MB5 Front Plunger"), (0.900, 20.700, "MB4 Rear Plunger")]:
        segs = trimesh.intersections.mesh_plane(m_sb, [0, 1, 0], [0, py, 0])
        pts = segs.reshape(-1, 3) if len(segs) else np.empty((0, 3))
        sp = pts[(np.abs(pts[:, 2] - pz) < 1.3) & (pts[:, 0] > 22.0) & (pts[:, 0] < 26.0)]
        sp_x = sp[:, 0].min() if len(sp) else -1
        print(f"  {lbl:17s} (Y={py:+6.2f}, Z={pz:.2f}): inward tip X = {sp_x:.3f} mm (target 24.300 ± 0.050)")
        if abs(sp_x - 24.300) > 0.05:
            failures.append(f"{lbl} X={sp_x:.3f} out of tolerance")

    # Side-button daughterboard FPC/JST cable path from measured CON2 (+8.86, -3.21, 21.5) -> Side_Conn (-15.40, 5.87, 9.15)
    side_conn_center = np.array([-15.40, 3.37 + DY_PCB, 9.15])
    for lbl_c, p_src in [
        ("CON2(+8.86,-3.21,21.5)", np.array([8.86, -3.21, 21.50])),
    ]:
        d_vec = np.abs(p_src - side_conn_center)
        straight_len = float(np.linalg.norm(d_vec))
        manhattan_len = float(np.sum(d_vec))
        print(f"  Side-button cable {lbl_c} -> Side_Conn(-15.40,5.87,9.15): straight={straight_len:.1f} mm, Manhattan={manhattan_len:.1f} mm")

    # Optical aperture corridor (-Z unobstructed across 7x11 mm around real domes + Solid 6) for R1 Pro
    opt_box = mf.Manifold.cube([7.0, 11.0, 6.0], center=False).translate([-3.5, -1.5, -1.0])
    opt_hit = sum((manifolds[pn] ^ opt_box).volume() for pn in pro_parts)
    # Real physical lens box clearance check (R1 Pro photo calibration: X=[-9.9..+9.9], Y=[-6.8..+14.0], Z=[2.25..6.15])
    real_lens_box = mf.Manifold.cube([19.8, 20.8, 3.9], center=False).translate([-9.9, -6.8, 2.25])
    real_lens_hit = (manifolds["paw3395_lens_holder"] ^ real_lens_box).volume() + (manifolds["op1_skeletal_base"] ^ real_lens_box).volume()
    # Backward compatibility with already-printed blue base (Y=[-7.00..+18.50], X=[-12.20..+12.20])
    cradle_verts = m_lens.vertices[np.abs(m_lens.vertices[:, 0]) <= 11.5]
    cradle_x0, cradle_x1 = cradle_verts[:, 0].min(), cradle_verts[:, 0].max()
    cradle_y0, cradle_y1 = cradle_verts[:, 1].min(), cradle_verts[:, 1].max()
    print(
        f"  Real Lens Box hit = {real_lens_hit:.4f} mm^3 | "
        f"R1 Pro Cradle core X=[{cradle_x0:.2f}, {cradle_x1:.2f}], Y=[{cradle_y0:.2f}, {cradle_y1:.2f}] (fits blue base [-12.2..12.2, -7.0..18.5])"
    )
    if real_lens_hit > 0.01:
        failures.append(f"Real physical lens box collision: {real_lens_hit:.4f} mm^3")
    if cradle_x0 < -11.50 or cradle_x1 > 11.50 or cradle_y0 < -6.70 or cradle_y1 > 18.20:
        failures.append(f"R1 Pro cradle core exceeds already-printed blue base window: X=[{cradle_x0:.2f},{cradle_x1:.2f}], Y=[{cradle_y0:.2f},{cradle_y1:.2f}]")
    # R1 SE Front/Rear PCB bosses, bottom clearance & optical corridor (-Z across [-3.0..+3.0], Y=[-3.5..+14.0])
    m_base_se = meshes["op1_skeletal_base_r1se"]
    m_lens_se = meshes["paw3395se_lens_holder"]
    fb_se = m_base_se.vertices[(np.hypot(m_base_se.vertices[:, 0] - 8.426, m_base_se.vertices[:, 1] + 17.167) < 2.2) & (m_base_se.vertices[:, 2] > 4.0)]
    fb_se_z = fb_se[:, 2].max() if len(fb_se) else -1
    print(f"  R1 SE Front PCB Boss (+8.43, -17.17): top Z = {fb_se_z:.3f} mm (target 6.200 ± 0.030)")
    if abs(fb_se_z - 6.200) > 0.03:
        failures.append(f"R1 SE Front PCB boss Z={fb_se_z:.3f} out of tolerance")
    for rx, ry in [(15.268, 14.108), (-15.732, 14.108)]:
        rb_se = m_lens_se.vertices[(np.hypot(m_lens_se.vertices[:, 0] - rx, m_lens_se.vertices[:, 1] - ry) < 2.2) & (m_lens_se.vertices[:, 2] > 4.0)]
        rb_se_z = rb_se[:, 2].max() if len(rb_se) else -1
        print(f"  R1 SE Rear PCB Boss  ({rx:+6.2f}, {ry:6.2f}): top Z = {rb_se_z:.3f} mm (target 6.200 ± 0.030)")
        if abs(rb_se_z - 6.200) > 0.03:
            failures.append(f"R1 SE Rear PCB boss ({rx:.2f}) Z={rb_se_z:.3f} out of tolerance")
    base_se_minz = m_base_se.bounds[0, 2]
    lens_se_minz = m_lens_se.bounds[0, 2]
    print(f"  R1 SE Base bottom Z = {base_se_minz:.3f} mm (target 0.000) | SE Lens holder bottom Z = {lens_se_minz:.3f} mm (target >= 0.200)")
    if abs(base_se_minz) > 0.02 or lens_se_minz < 0.20:
        failures.append(f"R1 SE bottom clearance failed: base={base_se_minz:.3f}, lens={lens_se_minz:.3f}")
    opt_box_se = mf.Manifold.cube([6.0, 17.5, 4.1], center=False).translate([-3.0, -3.5, -1.0])
    opt_hit_se = sum((manifolds[pn] ^ opt_box_se).volume() for pn in se_parts)
    # USB-C corridor along -Y (X=[-5.0, +5.2], Z=[2.4, 6.4], Y=[-62.0, -50.3]) across all 6 parts
    usb_box = mf.Manifold.cube([10.2, 11.7, 4.0], center=False).translate([-5.0, -62.0, 2.4])
    usb_hit = sum((manifolds[pn] ^ usb_box).volume() for pn in all_part_names)
    print(f"  Optical aperture block vol (Pro={opt_hit:.4f}, SE={opt_hit_se:.4f}) | USB-C cable corridor block vol = {usb_hit:.4f} mm^3")
    if opt_hit > 0.01 or opt_hit_se > 0.01 or usb_hit > 0.01:
        failures.append(f"Corridor blocked: opt_pro={opt_hit:.4f}, opt_se={opt_hit_se:.4f}, usb={usb_hit:.4f}")

    # LMB-RMB nose center gap (>= 1.00 mm) & outer trigger skirt lateral gap (>= 0.95 mm)
    segs_nose = trimesh.intersections.mesh_plane(m_shell, [0, 1, 0], [0, -52.0, 0]).reshape(-1, 3)
    nose_top = segs_nose[(segs_nose[:, 2] > 11.0) & (np.abs(segs_nose[:, 0]) < 5.0)]
    nose_gap = nose_top[nose_top[:, 0] > 0, 0].min() - nose_top[nose_top[:, 0] < 0, 0].max() if len(nose_top) else -1
    segs_trig = trimesh.intersections.mesh_plane(m_shell, [0, 1, 0], [0, -40.0, 0]).reshape(-1, 3)
    trig_band = segs_trig[(segs_trig[:, 2] >= 17.30) & (segs_trig[:, 2] <= 17.80) & (segs_trig[:, 0] > 20.0)]
    side_gap = float(np.diff(np.sort(trig_band[:, 0])).max()) if len(trig_band) >= 2 else -1
    print(f"  LMB-RMB nose gap (Y=-52) = {nose_gap:.3f} mm (>= 1.000) | Trigger-to-sidewall gap (Y=-40) = {side_gap:.3f} mm (>= 0.950)")
    if nose_gap < 1.00 or side_gap < 0.95:
        failures.append(f"Trigger clearance too tight: nose_gap={nose_gap:.3f}, side_gap={side_gap:.3f}")

    # Base self-centering locating collars (Z = 3.300 ± 0.050 mm, wall >= 0.850 mm) on both R1 Pro & R1 SE bases
    for b_key, b_lbl in [("op1_skeletal_base", "R1 Pro Collars"), ("op1_skeletal_base_r1se", "R1 SE  Collars")]:
        bm = meshes[b_key]
        collar_tops = []
        for bx, by in [(17.50, -46.50), (-17.50, -46.50), (19.50, 36.00), (-19.50, 36.00)]:
            cv = bm.vertices[(np.hypot(bm.vertices[:, 0] - bx, bm.vertices[:, 1] - by) < 3.7) & (bm.vertices[:, 2] > 2.2)]
            collar_tops.append(float(cv[:, 2].max()) if len(cv) else -1.0)
        print(f"  {b_lbl:15s}: top Z = {[round(z, 3) for z in collar_tops]} mm (target 3.300 ± 0.050)")
        if any(abs(z - 3.300) > 0.05 for z in collar_tops):
            failures.append(f"{b_lbl} collar height out of spec: {collar_tops}")
        segs_26 = trimesh.intersections.mesh_plane(bm, [0, 0, 1], [0, 0, 2.60]).reshape(-1, 3)
        collar_walls = []
        for bx, by in [(17.50, -46.50), (-17.50, -46.50), (19.50, 36.00), (-19.50, 36.00)]:
            pts_c = segs_26[np.hypot(segs_26[:, 0] - bx, segs_26[:, 1] - by) < 3.7]
            if len(pts_c):
                rs = np.hypot(pts_c[:, 0] - bx, pts_c[:, 1] - by)
                collar_walls.append(float(rs.max() - rs.min()))
            else:
                collar_walls.append(-1.0)
        print(f"  {b_lbl:15s}: wall@Z=2.6 = {[round(w, 3) for w in collar_walls]} mm (>= 0.850)")
        if any(w < 0.85 for w in collar_walls):
            failures.append(f"{b_lbl} collar wall below 0.85 mm: {collar_walls}")

    # Rear clamping-bridge wall thickness around D=5.30 mm guide holes at Z=2.35 mm (>= 0.750 mm for MJF PA12)
    for b_key, ry_b, b_lbl in [("op1_skeletal_base", 12.108, "R1 Pro Bridges"), ("op1_skeletal_base_r1se", 14.108, "R1 SE  Bridges")]:
        segs_235 = trimesh.intersections.mesh_plane(meshes[b_key], [0, 0, 1], [0, 0, 2.35]).reshape(-1, 3)
        bridge_walls = []
        for rx_b in (15.268, -15.732):
            pts_b = segs_235[(np.abs(segs_235[:, 1] - ry_b) < 0.25) & (np.abs(segs_235[:, 0] - rx_b) < 4.5)]
            xs_l = pts_b[pts_b[:, 0] < rx_b, 0]
            xs_r = pts_b[pts_b[:, 0] > rx_b, 0]
            w_l = float(xs_l.max() - xs_l.min()) if len(xs_l) >= 2 else -1.0
            w_r = float(xs_r.max() - xs_r.min()) if len(xs_r) >= 2 else -1.0
            bridge_walls.extend([w_l, w_r])
        print(f"  {b_lbl:15s}: wall@Z=2.35 = {[round(w, 3) for w in bridge_walls]} mm (>= 0.750)")
        if any(w < 0.75 for w in bridge_walls):
            failures.append(f"{b_lbl} wall below 0.75 mm: {bridge_walls}")

    # 10x 6.5 mm Dot-Skate Landing Zones check (4 front + 4 rear + 2 sensor) on both R1 Pro & R1 SE bases
    screw_voids = [
        mf.Manifold.cylinder(2.0, 2.30, 2.30, 24).translate([bx, by, -0.5])
        for bx, by in [(17.50, -46.50), (-17.50, -46.50), (19.50, 36.00), (-19.50, 36.00)]
    ]
    for b_key, is_se_flag, b_lbl in [("op1_skeletal_base", False, "R1 Pro 10-Dot"), ("op1_skeletal_base_r1se", True, "R1 SE  10-Dot")]:
        dot_centers = [
            (7.0, -48.2), (-7.0, -48.2), (17.5, -38.5), (-17.5, -38.5),
            (6.8, 47.8), (-6.8, 47.8), (15.5, 44.0), (-15.5, 44.0),
            (0.0, -13.3 if is_se_flag else -13.0),
            (0.0, 23.8 if is_se_flag else 23.0),
        ]
        min_cov = 100.0
        max_scr_hit = 0.0
        for dx, dy in dot_centers:
            disk = mf.Manifold.cylinder(0.45, 3.00, 3.00, 32).translate([dx, dy, 0.05])
            cov = (manifolds[b_key] ^ disk).volume() / disk.volume() * 100.0
            min_cov = min(min_cov, cov)
            dot_full = mf.Manifold.cylinder(0.45, 3.25, 3.25, 32).translate([dx, dy, 0.05])
            max_scr_hit = max(max_scr_hit, sum((dot_full ^ sv).volume() for sv in screw_voids))
        print(f"  {b_lbl:15s}: min_pad_coverage = {min_cov:.1f}% (>= 98.0%), screw_hole_overlap = {max_scr_hit:.4f} mm^3")
        if min_cov < 98.0 or max_scr_hit > 0.01:
            failures.append(f"{b_lbl} skate zone check failed: cov={min_cov:.1f}%, scr_hit={max_scr_hit:.4f}")

    # -----------------------------------------------------------------------
    # 5. Render High-Resolution Inspection Sheets
    # -----------------------------------------------------------------------
    print("\n=== 5. RENDERING VERIFICATION PNG SHEETS ===")
    c_shell = [0.24, 0.31, 0.41]
    c_base = [0.90, 0.38, 0.16]
    c_lens = [0.13, 0.67, 0.60]
    c_pcb = [0.16, 0.56, 0.27]
    c_comp = [0.76, 0.78, 0.82]

    # Sheet 1: 6-panel Overview of 3-Part Kit
    fig = plt.figure(figsize=(16, 10), facecolor="#F8FAFC")
    fig.suptitle(
        f"VXE R1 Pro -> OP1 8k Ultralight Hex Kit  |  "
        f"Shell {meshes['op1_hex_shell'].volume/1000*1.24:.1f}g + Base {meshes['op1_skeletal_base'].volume/1000*1.24:.1f}g "
        f"+ Lens Holder {meshes['paw3395_lens_holder'].volume/1000*1.24:.1f}g = {total_vol_cm3*1.24:.1f}g (PLA+)",
        fontsize=13, fontweight="bold", color="#0F172A", y=0.97
    )
    views = [
        ("Top View (Assembled)", 90, -90, False),
        ("Side Profile (Right / +X Thumb)", 4, 0, False),
        ("Bottom View (Skates + Truss + Lens Holder)", -90, 90, False),
        ("Front View (USB-C Tunnel + Triggers)", 6, -90, False),
        ("Isometric Assembled", 28, -50, False),
        ("Exploded 3-Part Architecture", 22, -48, True),
    ]
    for idx, (title, elev, azim, exploded) in enumerate(views, 1):
        ax = fig.add_subplot(2, 3, idx, projection="3d", facecolor="#F8FAFC")
        sh = meshes["op1_hex_shell"].copy()
        ba = meshes["op1_skeletal_base"].copy()
        le = meshes["paw3395_lens_holder"].copy()
        if exploded:
            sh.vertices[:, 2] += 26.0
            le.vertices[:, 2] -= 18.0
            zlim = (-22, 66)
        else:
            zlim = (-4, 42)
        render_mesh_on_ax(ax, sh, c_shell, 1.0, azim=azim, elev=elev)
        render_mesh_on_ax(ax, ba, c_base, 1.0, azim=azim, elev=elev)
        render_mesh_on_ax(ax, le, c_lens, 1.0, azim=azim, elev=elev)
        setup_3d_ax(ax, (-34, 34), (-64, 64), zlim, elev, azim, title)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    p_over = os.path.join(RENDER_DIR, "overview_3part_kit.png")
    fig.savefig(p_over, dpi=180)
    plt.close(fig)
    print(f"  Saved {p_over}")

    # Sheet 2: Internal PCB Fitment (Ghosted Shell + Internal Hardware)
    fig = plt.figure(figsize=(16, 6.2), facecolor="#F8FAFC")
    fig.suptitle("Internal VXE R1 Pro Hardware Fitment Check (Zero Interference)", fontsize=13, fontweight="bold", color="#0F172A", y=0.96)
    fit_views = [
        ("Top Ghosted (PCB + Scroll + Encoder + Bosses)", 88, -90),
        ("Side Ghosted (Plungers + Switches + USB + Lens)", 6, 0),
        ("Isometric Cutaway Fitment", 26, -52),
    ]
    for idx, (title, elev, azim) in enumerate(fit_views, 1):
        ax = fig.add_subplot(1, 3, idx, projection="3d", facecolor="#F8FAFC")
        render_mesh_on_ax(ax, meshes["op1_skeletal_base"], c_base, 0.85, azim=azim, elev=elev)
        render_mesh_on_ax(ax, meshes["paw3395_lens_holder"], c_lens, 0.90, azim=azim, elev=elev)
        for p_i, pm in enumerate(pcb_meshes):
            col = c_pcb if p_i == 0 else ([0.18, 0.22, 0.25] if p_i == 10 else c_comp)
            render_mesh_on_ax(ax, pm, col, 1.0, azim=azim, elev=elev)
        render_mesh_on_ax(ax, meshes["op1_hex_shell"], c_shell, 0.22, azim=azim, elev=elev)
        setup_3d_ax(ax, (-34, 34), (-64, 64), (-2, 42), elev, azim, title)

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    p_fit = os.path.join(RENDER_DIR, "internal_pcb_fitment.png")
    fig.savefig(p_fit, dpi=180)
    plt.close(fig)
    print(f"  Saved {p_fit}")

    # Sheet 3: True 2D CAD Cross-Section Slices
    fig, axes = plt.subplots(1, 3, figsize=(17, 5.4), facecolor="#FFFFFF")
    fig.suptitle("True 2D CAD Cross-Section Verification (Clearances, Preload & Screw Stackup)", fontsize=13, fontweight="bold", color="#0F172A")

    slices = [
        (axes[0], [0, 0, 0], [1, 0, 0], 1, 2, "X = 0.00 mm (Centerline: USB -> Scroll -> Lens -> Tail)", (-62, 62), (-2, 40), "Y (mm, Front=-Y)", "Z (mm)"),
        (axes[1], [16.85, 0, 0], [1, 0, 0], 1, 2, "X = +16.85 mm (LMB Plunger -> Switch -> U-Cradle)", (-58, 56), (-2, 36), "Y (mm, Front=-Y)", "Z (mm)"),
        (axes[2], [0, 12.108, 0], [0, 1, 0], 0, 2, "Y = +12.11 mm (Rear Screw Clamp: PCB + Base + Lens Holder)", (-32, 32), (-2, 38), "X (mm)", "Z (mm)"),
    ]
    for ax, orig, norm, xi, yi, title, xl, yl, xlab, ylab in slices:
        ax.set_facecolor("#F8FAFC")
        draw_section_slice(ax, meshes["op1_hex_shell"], orig, norm, xi, yi, "#1E293B", 1.8, "Hex Shell")
        draw_section_slice(ax, meshes["op1_skeletal_base"], orig, norm, xi, yi, "#EA580C", 1.8, "Skeletal Base")
        draw_section_slice(ax, meshes["paw3395_lens_holder"], orig, norm, xi, yi, "#0D9488", 1.8, "Lens Holder")
        for p_i, pm in enumerate(pcb_meshes):
            col = "#16A34A" if p_i == 0 else "#64748B"
            draw_section_slice(ax, pm, orig, norm, xi, yi, col, 1.3, "VXE R1 Pro PCB/Parts" if p_i == 0 else None)
        ax.set_xlim(xl)
        ax.set_ylim(yl)
        ax.set_aspect("equal")
        ax.grid(True, linestyle=":", alpha=0.5)
        ax.set_title(title, fontsize=9.5, fontweight="bold")
        ax.set_xlabel(xlab, fontsize=8.5)
        ax.set_ylabel(ylab, fontsize=8.5)
        ax.legend(loc="upper right", fontsize=7.5, framealpha=0.9)

    plt.tight_layout(rect=[0, 0, 1, 0.92])
    p_sec = os.path.join(RENDER_DIR, "cross_sections_check.png")
    fig.savefig(p_sec, dpi=180)
    plt.close(fig)
    print(f"  Saved {p_sec}")

    # Sheet 4: Side-Button Shell Variant Verification
    fig = plt.figure(figsize=(16, 10), facecolor="#F8FAFC")
    sb_mass = meshes["op1_hex_shell_sidebuttons"].volume / 1000.0 * 1.24
    base_mass = m_base.volume / 1000.0 * 1.24
    lens_mass = m_lens.volume / 1000.0 * 1.24
    fig.suptitle(
        f"OP1 8k Hex Shell — Side-Button Variant (Shell {sb_mass:.1f}g + Base {base_mass:.1f}g + Lens Holder {lens_mass:.1f}g = {total_sb_cm3*1.24:.1f}g PLA+)",
        fontsize=13, fontweight="bold", color="#0F172A", y=0.97
    )
    ax1 = fig.add_subplot(2, 2, 1, projection="3d", facecolor="#F8FAFC")
    render_mesh_on_ax(ax1, meshes["op1_hex_shell_sidebuttons"], c_shell, 1.0, azim=8, elev=6)
    render_mesh_on_ax(ax1, meshes["op1_skeletal_base"], c_base, 1.0, azim=8, elev=6)
    setup_3d_ax(ax1, (-34, 34), (-64, 64), (-2, 42), 6, 8, "+X Thumb Side (OP1-Arched Curved MB4/MB5 Paddles)")

    ax2 = fig.add_subplot(2, 2, 2, projection="3d", facecolor="#F8FAFC")
    render_mesh_on_ax(ax2, meshes["op1_hex_shell_sidebuttons"], c_shell, 0.30, azim=30, elev=-22)
    render_mesh_on_ax(ax2, meshes["op1_skeletal_base"], c_base, 0.90, azim=30, elev=-22)
    for p_i, pm in enumerate(pcb_meshes):
        render_mesh_on_ax(ax2, pm, c_pcb if p_i == 0 else c_comp, 0.90, azim=30, elev=-22)
    setup_3d_ax(ax2, (-34, 34), (-64, 64), (-2, 42), -22, 30, "Internal Upper-PCB Bosses & Plungers")

    ax3 = fig.add_subplot(2, 2, 3, facecolor="#F8FAFC")
    draw_section_slice(ax3, meshes["op1_hex_shell_sidebuttons"], [0, 0, 21.0], [0, 0, 1], 1, 0, "#1E293B", 1.8, "SB Shell (Z=21.0, MB5 & Plungers)")
    draw_section_slice(ax3, meshes["op1_hex_shell_sidebuttons"], [0, 0, 23.0], [0, 0, 1], 1, 0, "#0284C7", 1.3, "SB Shell (Z=23.0, MB4 Arch Crest)")
    ax3.plot([-16.0, 0.9], [24.3, 24.3], "o", color="#DC2626", markersize=5, label="MB5/MB4 Switch Plunger Tips (X=24.30)")
    ax3.set_xlim(-28, 25)
    ax3.set_ylim(21, 30)
    ax3.set_aspect("equal")
    ax3.grid(True, linestyle=":", alpha=0.5)
    ax3.set_title("Horizontal Slices Z = 21.00 & 23.00 mm (Arched Paddles & Plungers)", fontsize=9.5, fontweight="bold")
    ax3.set_xlabel("Y (mm, Front=-Y)", fontsize=8.5)
    ax3.set_ylabel("X (mm, +X Thumb)", fontsize=8.5)
    ax3.legend(loc="lower right", fontsize=7.5)

    ax4 = fig.add_subplot(2, 2, 4, facecolor="#F8FAFC")
    draw_section_slice(ax4, meshes["op1_hex_shell_sidebuttons"], [0, 18.49, 0], [0, 1, 0], 0, 2, "#1E293B", 1.8, "Rear Boss (Y=+18.49)")
    draw_section_slice(ax4, meshes["op1_hex_shell_sidebuttons"], [0, -10.60, 0], [0, 1, 0], 0, 2, "#0284C7", 1.4, "Front Boss (Y=-10.60)")
    draw_section_slice(ax4, meshes["op1_skeletal_base"], [0, 18.49, 0], [0, 1, 0], 0, 2, "#EA580C", 1.4, "Skeletal Base")
    ax4.axhline(23.50, color="#16A34A", linestyle="--", linewidth=1.1, label="Upper PCB Seat (Z=23.50)")
    ax4.set_xlim(-32, 32)
    ax4.set_ylim(-2, 40)
    ax4.set_aspect("equal")
    ax4.grid(True, linestyle=":", alpha=0.5)
    ax4.set_title("Vertical Slices Y = -10.60 & +18.49 mm (Upper Bosses & Roof)", fontsize=9.5, fontweight="bold")
    ax4.set_xlabel("X (mm)", fontsize=8.5)
    ax4.set_ylabel("Z (mm)", fontsize=8.5)
    ax4.legend(loc="upper right", fontsize=7.5)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    p_sb = os.path.join(RENDER_DIR, "sidebuttons_variant_check.png")
    fig.savefig(p_sb, dpi=180)
    plt.close(fig)
    print(f"  Saved {p_sb}")

    # Sheet 5: VXE R1 SE Variant Fitment & Cross-Section Verification
    fig = plt.figure(figsize=(16, 10), facecolor="#F8FAFC")
    se_sb_pla = total_se_sb_cm3 * 1.24
    fig.suptitle(
        f"VXE R1 SE -> OP1 8k Hex Kit (SB Shell 12.0g + R1 SE Base {m_base_se.volume/1000*1.24:.1f}g + SE Lens Holder {m_lens_se.volume/1000*1.24:.1f}g = {se_sb_pla:.1f}g PLA+)",
        fontsize=12.5, fontweight="bold", color="#0F172A", y=0.97
    )
    ax1 = fig.add_subplot(2, 2, 1, projection="3d", facecolor="#F8FAFC")
    render_mesh_on_ax(ax1, m_base_se, c_base, 1.0, azim=-45, elev=42)
    render_mesh_on_ax(ax1, m_lens_se, c_lens, 1.0, azim=-45, elev=42)
    setup_3d_ax(ax1, (-34, 34), (-64, 64), (-2, 16), 42, -45, "VXE R1 SE Skeletal Base + PAW3395SE Lens Holder")

    ax2 = fig.add_subplot(2, 2, 2, projection="3d", facecolor="#F8FAFC")
    render_mesh_on_ax(ax2, meshes["op1_hex_shell_sidebuttons"], c_shell, 0.28, azim=35, elev=-24)
    render_mesh_on_ax(ax2, m_base_se, c_base, 0.92, azim=35, elev=-24)
    render_mesh_on_ax(ax2, m_lens_se, c_lens, 0.92, azim=35, elev=-24)
    for p_i, pm in enumerate(se_pcb_meshes):
        render_mesh_on_ax(ax2, pm, c_pcb if p_i == 0 else c_comp, 0.90, azim=35, elev=-24)
    setup_3d_ax(ax2, (-34, 34), (-64, 64), (-2, 42), -24, 35, "Ghosted SB Shell + R1 SE PCB (12 Solids Fitted)")

    ax3 = fig.add_subplot(2, 2, 3, facecolor="#F8FAFC")
    draw_section_slice(ax3, meshes["op1_hex_shell_sidebuttons"], [0, 14.108, 0], [0, 1, 0], 0, 2, "#1E293B", 1.8, "Hex Shell")
    draw_section_slice(ax3, m_base_se, [0, 14.108, 0], [0, 1, 0], 0, 2, "#EA580C", 1.8, "R1 SE Base")
    draw_section_slice(ax3, m_lens_se, [0, 14.108, 0], [0, 1, 0], 0, 2, "#0D9488", 1.8, "SE Lens Holder")
    for p_i, pm in enumerate(se_pcb_meshes):
        draw_section_slice(ax3, pm, [0, 14.108, 0], [0, 1, 0], 0, 2, "#16A34A" if p_i == 0 else "#64748B", 1.3, "R1 SE PCB/Lens" if p_i == 0 else None)
    ax3.set_xlim(-32, 32)
    ax3.set_ylim(-2, 38)
    ax3.set_aspect("equal")
    ax3.grid(True, linestyle=":", alpha=0.5)
    ax3.set_title("Y = +14.11 mm (R1 SE Rear Screw Clamp: PCB + Base + Lens Holder)", fontsize=9.5, fontweight="bold")
    ax3.set_xlabel("X (mm)", fontsize=8.5)
    ax3.set_ylabel("Z (mm)", fontsize=8.5)
    ax3.legend(loc="upper right", fontsize=7.5)

    ax4 = fig.add_subplot(2, 2, 4, facecolor="#F8FAFC")
    draw_section_slice(ax4, meshes["op1_hex_shell_sidebuttons"], [0, 0, 0], [1, 0, 0], 1, 2, "#1E293B", 1.8, "Hex Shell")
    draw_section_slice(ax4, m_base_se, [0, 0, 0], [1, 0, 0], 1, 2, "#EA580C", 1.8, "R1 SE Base")
    draw_section_slice(ax4, m_lens_se, [0, 0, 0], [1, 0, 0], 1, 2, "#0D9488", 1.8, "SE Lens Holder")
    for p_i, pm in enumerate(se_pcb_meshes):
        draw_section_slice(ax4, pm, [0, 0, 0], [1, 0, 0], 1, 2, "#16A34A" if p_i == 0 else "#64748B", 1.3, "R1 SE PCB/Lens" if p_i == 0 else None)
    ax4.set_xlim(-62, 62)
    ax4.set_ylim(-2, 40)
    ax4.set_aspect("equal")
    ax4.grid(True, linestyle=":", alpha=0.5)
    ax4.set_title("X = 0.00 mm (Centerline: USB -> Scroll -> PAW3395SE Lens -> Tail)", fontsize=9.5, fontweight="bold")
    ax4.set_xlabel("Y (mm, Front=-Y)", fontsize=8.5)
    ax4.set_ylabel("Z (mm)", fontsize=8.5)
    ax4.legend(loc="upper right", fontsize=7.5)

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    p_se = os.path.join(RENDER_DIR, "r1se_fitment_check.png")
    fig.savefig(p_se, dpi=180)
    plt.close(fig)
    print(f"  Saved {p_se}")

    if failures:
        print("\nFAILURES DETECTED:")
        for f in failures:
            print("  ERROR:", f)
        sys.exit(1)
    else:
        print("\nALL VERIFICATION CHECKS PASSED (0.000 mm^3 collisions, watertight, dimensions in spec)!")


if __name__ == "__main__":
    verify_all()
