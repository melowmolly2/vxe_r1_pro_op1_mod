"""Parametric CAD generator for VXE R1 Pro -> Endgame Gear OP1 8k Hex Mod Kit.

Generates a 3-part FDM-printable (0.4 mm nozzle) ultralight conversion kit:
  1. op1_hex_shell      : OP1 8k shell (side buttons deleted via symmetry,
                          living-hinge LMB/RMB triggers, click plungers,
                          lengthened scroll slot, USB arch, 4 internal bosses,
                          and rounded-hexagon weight-reduction cutouts).
  2. op1_skeletal_base  : OP1-matched open-truss skeletal base frame with 4 coplanar
                          PTFE dot-skate pads, 4 counterbored shell mounts, front
                          PCB boss, dual under-switch cradles, rear battery pad,
                          and keyed central sensor window.
  3. paw3395_lens_holder: Bottom-up self-clamping PAW3395 optical lens cradle with
                          stray-light shield aperture and 2 integrated rear PCB
                          standoffs.

Coordinate convention (Master Frame):
  +X = Left (LMB / thumb side), -X = Right (RMB / pinky side)
  -Y = Front (USB-C / scroll), +Y = Rear (palm hump)
  +Z = Up (Z = 0.000 mm is the bottom mousepad/skate-pad contact plane)
"""

import os
import math
import time
import numpy as np
import trimesh
from shapely.geometry import Polygon, MultiPolygon, Point as ShpPoint, LineString
from shapely.ops import unary_union

from build123d import (
    Align,
    Axis,
    Box,
    BuildPart,
    BuildSketch,
    Compound,
    Cylinder,
    Edge,
    Face,
    Keep,
    Location,
    Locations,
    Mode,
    Plane,
    Polygon as BdPolygon,
    RegularPolygon,
    SlotOverall,
    Solid,
    Vector,
    Wire,
    export_step,
    extrude,
    fillet,
    import_step,
    loft,
    make_face,
)
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut, BRepAlgoAPI_Fuse
from OCP.ShapeFix import ShapeFix_Shape

# ---------------------------------------------------------------------------
# Paths & Master Parameters
# ---------------------------------------------------------------------------
UPLOAD_DIR = os.environ.get(
    "VXE_SRC_DIR",
    r"C:/Users/Acer/.gemini/antigravity/brain/7ed88930-af45-4779-be02-b92b0c276c07/.user_uploaded",
)
PCB_STEP = os.path.join(UPLOAD_DIR, "media_1796389493099_35392d0b.step")
PCB_SE_STEP = os.path.join(UPLOAD_DIR, "media_1796791484733_80e8517c.step")
OP1_STEP = os.path.join(UPLOAD_DIR, "media_1796389664331_a093dc64.stp")

OUT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STEP_DIR = os.path.join(OUT_ROOT, "step")
STL_DIR = os.path.join(OUT_ROOT, "stl")

# Verified Step 1 alignment (Option A)
DZ_OP1 = 0.80
DY_PCB = 2.50
DZ_PCB = 6.20

# Derived PCB feature coordinates in Master Frame (VXE R1 Pro & VXE R1 SE)
PCB_BOSS_FRONT = (8.426, -19.667 + DY_PCB)    # (+8.426, -17.167)
PCB_BOSS_REAR_L = (15.268, 9.608 + DY_PCB)    # (+15.268, +12.108)
PCB_BOSS_REAR_R = (-15.732, 9.608 + DY_PCB)   # (-15.732, +12.108)
PCB_SE_BOSS_REAR_L = (15.268, 11.608 + DY_PCB)  # (+15.268, +14.108)
PCB_SE_BOSS_REAR_R = (-15.732, 11.608 + DY_PCB) # (-15.732, +14.108)
SWITCH_PLUNGER_X = 16.850
SWITCH_PLUNGER_Y = -37.882 + DY_PCB           # -35.382
SWITCH_TOP_Z = 7.800 + DZ_PCB                 # 14.000
LENS_OPTICAL_CENTER = (0.000, 4.200)
LENS_OPTICAL_CENTER_SE = (0.000, 5.250)

# Shell <-> Base fastener & PTFE dot-skate coordinates
SHELL_SCREWS_FRONT = [(17.50, -46.50), (-17.50, -46.50)]
SHELL_SCREWS_REAR = [(19.50, 36.00), (-19.50, 36.00)]
SKATE_PADS = [(17.50, -38.50), (-17.50, -38.50), (15.50, 44.00), (-15.50, 44.00)]

# Upper Side-Button Daughterboard & Thumb Paddles (for side-button shell variant)
UPPER_PCB_Z = 23.500
UPPER_BOSS_FRONT = (-1.060, -10.600)
UPPER_BOSS_REAR = (19.640, 18.490)
MB5_PLUNGER_CENTER = (24.300, -16.000, 20.500)
MB4_PLUNGER_CENTER = (24.300, 0.900, 20.700)

# MJF PA12 & 0.4 mm FDM nozzle tolerances
PILOT_HOLE_D = 1.84       # M2 self-tapping boss ID (tuned for MJF PA12)
POWDER_DRAIN_D = 1.20     # PA12 unsintered powder drain-hole diameter
CLEARANCE_HOLE_D = 2.40   # M2 clearance through-hole
COUNTERBORE_D = 4.60      # M2 pan-head counterbore
COUNTERBORE_DEPTH = 1.05
SHELL_BOTTOM_Z = 1.20     # Shell bottom flat trim plane
BASE_RIM_TOP_Z = 1.00     # 0.20 mm seam clearance below shell (FDM tolerance)
LENS_HOLDER_Z0 = 0.25     # 0.25 mm recessed above Z=0 skate plane


# ---------------------------------------------------------------------------
# OCCT Helpers
# ---------------------------------------------------------------------------
def fix_solid(shape) -> Solid:
    """Repair topology via ShapeFix_Shape and return a Solid/Compound."""
    fixer = ShapeFix_Shape(shape.wrapped)
    fixer.Perform()
    res = fixer.Shape()
    solids = Compound(res).solids()
    if len(solids) == 1:
        return solids[0]
    return Solid(res)


def fast_cut(target, cutters):
    """Batch boolean subtraction with OCCT engine."""
    if not cutters:
        return target
    res = target.cut(*cutters)
    return fix_solid(res)


def fast_fuse(shapes):
    """Batch boolean union with OCCT engine."""
    flat = []
    for s in shapes:
        sols = s.solids() if hasattr(s, "solids") else [s]
        flat.extend(sols if sols else [s])
    if len(flat) == 1:
        return flat[0]
    res = flat[0].fuse(*flat[1:])
    return fix_solid(res)


def shape_to_trimesh(shape, tolerance=0.012) -> trimesh.Trimesh:
    """Tessellate a build123d Shape cleanly via OCCT BRepMesh_IncrementalMesh into a watertight trimesh."""
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.BRep import BRep_Tool
    from OCP.TopLoc import TopLoc_Location
    from OCP.TopAbs import TopAbs_REVERSED
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components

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
    F = m.faces
    n_v = len(m.vertices)
    rows = np.concatenate([F[:, 0], F[:, 1], F[:, 2]])
    cols = np.concatenate([F[:, 1], F[:, 2], F[:, 0]])
    n_c, labels = connected_components(coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(n_v, n_v)), directed=False)
    if n_c > 1:
        f_labels = labels[F[:, 0]]
        counts = np.bincount(f_labels, minlength=n_c)
        keep_mask = counts[f_labels] >= 12
        if keep_mask.any():
            m.update_faces(keep_mask)
            m.remove_unreferenced_vertices()
    trimesh.repair.fix_normals(m)
    return m


def make_rounded_hex_face(across_flats=5.20, corner_r=0.75):
    """Create a 2D rounded regular hexagon Face centered at origin."""
    circum_r = across_flats / math.sqrt(3.0)
    with BuildSketch() as sk:
        RegularPolygon(radius=circum_r, side_count=6)
        fillet(sk.vertices(), radius=corner_r)
    return sk.sketch.faces()[0]


def shapely_poly_to_faces(geom):
    """Convert a shapely Polygon/MultiPolygon into a list of build123d Faces."""
    geoms = list(geom.geoms) if isinstance(geom, MultiPolygon) else [geom]
    faces = []
    for poly in geoms:
        if poly.is_empty or poly.area < 0.2:
            continue
        p = poly.simplify(0.03, preserve_topology=True)
        if p.is_empty or p.area < 0.2:
            continue
        sub_geoms = list(p.geoms) if isinstance(p, MultiPolygon) else [p]
        for sp in sub_geoms:
            ext = list(sp.exterior.coords)[:-1]
            if len(ext) < 3:
                continue
            face = make_face(BdPolygon(*ext, align=None).edges())
            if sp.interiors:
                holes = []
                for ring in sp.interiors:
                    rc = list(ring.coords)[:-1]
                    if len(rc) >= 3 and Polygon(rc).area > 0.1:
                        holes.append(make_face(BdPolygon(*rc, align=None).edges()))
                if holes:
                    face = face - holes
            faces.append(face)
    return faces


def extract_slice_polygons(mesh: trimesh.Trimesh, z_height: float):
    """Slice a trimesh horizontally at z_height and return closed shapely Polygons sorted by area."""
    from shapely.geometry import LineString
    from shapely.ops import polygonize
    segs = trimesh.intersections.mesh_plane(mesh, [0, 0, 1], [0, 0, z_height])
    if len(segs) == 0:
        return []
    lines = [
        LineString([(round(float(a[0]), 4), round(float(a[1]), 4)),
                    (round(float(b[0]), 4), round(float(b[1]), 4))])
        for a, b in segs
        if np.hypot(b[0] - a[0], b[1] - a[1]) > 1e-5
    ]
    polys = [p.buffer(0) for p in polygonize(lines) if p.area > 50.0]
    polys.sort(key=lambda g: g.area, reverse=True)
    return polys


# ---------------------------------------------------------------------------
# 1. Build OP1 Hex Shell (Standard + Side-Button Variant)
# ---------------------------------------------------------------------------
def _make_rounded_yz_bar(y0, y1, z0, z1, x0, x1, radius=0.50):
    """Create a rounded rectangular bar on Plane.YZ extruded along +X from x0 to x1."""
    yc = 0.5 * (y0 + y1)
    zc = 0.5 * (z0 + z1)
    dy = y1 - y0
    dz = z1 - z0
    with BuildSketch(Plane.YZ) as sk:
        BdPolygon(
            (yc - dy / 2.0, zc - dz / 2.0),
            (yc + dy / 2.0, zc - dz / 2.0),
            (yc + dy / 2.0, zc + dz / 2.0),
            (yc - dy / 2.0, zc + dz / 2.0),
            align=None,
        )
        fillet(sk.vertices(), radius=radius)
    return extrude(sk.sketch, amount=(x1 - x0)).moved(Location((x0, 0, 0)))


def _sb_arch_z(y: float) -> float:
    """OP1 8k parabolic side-button centerline curve (derived from OP1_Shell_NEW.stp)."""
    return 23.15 - 0.0068 * (y - 4.0) ** 2


def _sb_arch_slope(y: float) -> float:
    return -0.0136 * (y - 4.0)


def _sample_arch_capsule_yz(yc, length, height, n_side=12, n_cap=8):
    """Sample a smooth curved capsule following _sb_arch_z(y) in the (Y, Z) plane."""
    r = height / 2.0
    half_span = max(length / 2.0 - r, 0.15)
    y0, y1 = yc - half_span, yc + half_span
    pts = []
    for y in np.linspace(y0, y1, n_side, endpoint=False):
        sl = _sb_arch_slope(y)
        inv = 1.0 / math.hypot(1.0, sl)
        pts.append((float(y - r * sl * inv), float(_sb_arch_z(y) + r * inv)))
    ang_up1 = math.atan2(1.0, -_sb_arch_slope(y1))
    for a in np.linspace(ang_up1, ang_up1 - math.pi, n_cap, endpoint=False):
        pts.append((float(y1 + r * math.cos(a)), float(_sb_arch_z(y1) + r * math.sin(a))))
    for y in np.linspace(y1, y0, n_side, endpoint=False):
        sl = _sb_arch_slope(y)
        inv = 1.0 / math.hypot(1.0, sl)
        pts.append((float(y + r * sl * inv), float(_sb_arch_z(y) - r * inv)))
    ang_dn0 = math.atan2(-1.0, _sb_arch_slope(y0))
    for a in np.linspace(ang_dn0, ang_dn0 - math.pi, n_cap, endpoint=False):
        pts.append((float(y0 + r * math.cos(a)), float(_sb_arch_z(y0) + r * math.sin(a))))
    return pts


def _make_arch_thumb_cap(y_mid, dy=11.0, dz_full=3.80, x_back=-0.68, x_base=-0.22, x_peak=1.05):
    """Create a 3D-pillowed thumb cap curved along the OP1 parabolic arch in local coords centered at (0, y_mid, _sb_arch_z(y_mid))."""
    z_mid = _sb_arch_z(y_mid)
    angles_deg = [0.0, 20.0, 38.0, 54.0, 68.0, 79.0, 86.0]
    dome_faces = []
    for deg in angles_deg:
        th = math.radians(deg)
        s_x = math.sin(th)
        c_z = math.cos(th)
        c_y = 0.65 + 0.35 * c_z
        ly = max(dy * c_y, dz_full * c_z + 0.30)
        lz = max(dz_full * c_z, 0.28)
        x_pos = x_base + (x_peak - x_base) * s_x
        yz_pts = _sample_arch_capsule_yz(y_mid, ly, lz)
        pts3 = [Vector(x_pos, y - y_mid, z - z_mid) for y, z in yz_pts]
        dome_faces.append(Face(Wire(Edge.make_spline(pts3, periodic=True))))
    base_prism = extrude(dome_faces[0], amount=-(x_base - x_back), dir=(1, 0, 0))
    dome = loft(dome_faces, ruled=False)
    return fix_solid(base_prism + dome)


def _make_curved_slot_cutter(z_off, y0=-21.20, y1=5.20, half_w=0.30, x0=25.25, x1=31.60):
    """Create a 0.60 mm curved U-slot cutter following _sb_arch_z(y) + z_off with R=0.30 mm rounded ends."""
    ys = np.linspace(y0, y1, 32)
    poly = LineString([(float(y), float(_sb_arch_z(y) + z_off)) for y in ys]).buffer(
        half_w, cap_style=1, join_style=1, resolution=10
    )
    coords = list(poly.exterior.coords)[:-1]
    wire = Wire.make_polygon([Vector(x0, float(y), float(z)) for y, z in coords])
    return extrude(Face(wire), amount=(x1 - x0), dir=(1, 0, 0))


def build_op1_hex_shell(op1_solids, with_sidebuttons=False, hinge_thickness=0.85, variant_suffix=""):
    """Build symmetric OP1 8k hex shell; optionally include upper-PCB mounts & thumb paddles."""
    t0 = time.time()
    variant_name = ("op1_hex_shell_sidebuttons" if with_sidebuttons else "op1_hex_shell") + variant_suffix
    print(f"[Shell] Building {variant_name} (hinge={hinge_thickness:.2f} mm)...")
    raw_body, _, raw_t_pos = op1_solids

    # Shift OP1 vertically to Master Z frame
    body_s = raw_body.moved(Location((0, 0, DZ_OP1)))
    t_pos = raw_t_pos.moved(Location((0, 0, DZ_OP1)))

    # Heal +X side-button cutouts via -X -> +X bilateral mirror
    b_neg = body_s.split(Plane.YZ, keep=Keep.BOTTOM)  # Keep.BOTTOM on Plane.YZ is X <= 0
    b_pos = b_neg.mirror(Plane.YZ)
    body_raw_sym = fast_fuse([b_neg, b_pos])

    # Trim bottom flat at SHELL_BOTTOM_Z = 1.20 mm so it mates cleanly onto skeletal base
    trim_bottom = Box(100, 160, 20).moved(Location((0, 0, SHELL_BOTTOM_Z - 10.0)))
    # Cut clean front USB-C arch at nose (Y < -49.5, |X| < 6.1, Z < 8.4)
    with BuildSketch(Plane.XZ) as usb_sk:
        BdPolygon(
            (-6.00, -2.0),
            (6.20, -2.0),
            (6.20, 6.40),
            (4.20, 8.40),
            (-4.00, 8.40),
            (-6.00, 6.40),
            align=None,
        )
    usb_arch_cutter = extrude(usb_sk.sketch, amount=15.0, both=False).moved(
        Location((0, -49.0, 0))
    )
    body_sym = fast_cut(body_raw_sym, [trim_bottom, usb_arch_cutter])

    # Build watertight symmetric triggers from Solid 2 (+X)
    t_neg = t_pos.mirror(Plane.YZ)

    # Cut LMB/RMB nose center gap (0.50 -> 1.10 mm) & outer trigger skirt lateral clearance (0.50 -> ~1.05 mm)
    nose_gap_cutter = Box(1.10, 22.0, 25.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((0.0, -52.0, 8.0))
    )
    with BuildSketch(Plane.XY) as side_rel_sk:
        BdPolygon(
            (25.20, -53.0),
            (23.60, -51.5),
            (23.70, -50.0),
            (23.82, -48.0),
            (23.97, -45.0),
            (24.11, -40.0),
            (24.13, -35.0),
            (24.03, -30.0),
            (23.81, -25.0),
            (23.47, -20.0),
            (23.01, -15.0),
            (22.10, -12.5),
            (32.00, -12.5),
            (32.00, -53.0),
            align=None,
        )
    side_rel_pos = extrude(side_rel_sk.sketch, amount=26.0).moved(Location((0, 0, 8.0)))
    side_rel_neg = side_rel_pos.mirror(Plane.YZ)

    # Lengthen scroll wheel slot cleanly between triggers: X=[-4.15, +4.15], Y=[-46.0, -18.0]
    with BuildSketch(Plane.XY) as scr_sk2:
        with Locations((0, -32.0)):
            SlotOverall(width=28.0, height=8.30, rotation=90)  # X width=8.30 (±4.15), Y=[-46.0..-18.0]
    scroll_cutter = extrude(scr_sk2.sketch, amount=30.0).moved(Location((0, 0, 10.0)))
    t_pos = fast_cut(t_pos, [scroll_cutter, nose_gap_cutter, side_rel_pos])
    t_neg = fast_cut(t_neg, [scroll_cutter, nose_gap_cutter, side_rel_neg])

    # Build living-hinge flex straps connecting triggers to body_sym across Y=[-15.2, -10.2]
    # Bridge spans X=±[6.5, 17.5] (11 mm wide), sloped to match roof curvature and recessed
    # >= 0.35 mm below the outer surface across the Y=[-12.89, -12.39] split gap.
    # Build living-hinge flex straps connecting triggers to body_sym across Y=[-15.7, -9.6]
    hinge_parts = {}
    for sign in (1.0, -1.0):
        strap = (
            Box(11.5, 6.2, hinge_thickness)
            .rotate(Axis.X, 18.5)
            .rotate(Axis.Y, 14.0 * sign)
            .moved(Location((12.0 * sign, -12.65, 31.20)))
        )
        hinge_parts[sign] = strap

    # Build LMB & RMB click plungers at (±16.850, -35.382)
    # Bottom pad Z=[14.15, 15.40] (0.15 mm pre-travel above switch plunger top at Z=14.000)
    # Cruciform upper stem overlaps pad (starting at Z=14.60) and fuses into trigger underside (Z~21.0..21.5)
    plunger_parts = {}
    for sign in (1.0, -1.0):
        px = SWITCH_PLUNGER_X * sign
        py = SWITCH_PLUNGER_Y
        with BuildSketch(Plane.XY) as pad_sk:
            BdPolygon(
                (px - 2.4, py - 2.4),
                (px + 2.4, py - 2.4),
                (px + 2.4, py + 2.4),
                (px - 2.4, py + 2.4),
                align=None,
            )
            fillet(pad_sk.vertices(), radius=0.6)
        pad = extrude(pad_sk.sketch, amount=1.25).moved(Location((0, 0, 14.15)))
        rib_y = Box(1.8, 4.6, 8.2, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(Location((px, py, 14.60)))
        rib_x = Box(4.6, 1.8, 8.2, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(Location((px, py, 14.60)))
        # Align.MIN puts rotation pivot right on the cut face at Z=21.45 (safely inside trigger skin 21.0..21.85)
        stem_top_cut = (
            Box(10.0, 10.0, 10.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
            .rotate(Axis.X, 24.0)
            .rotate(Axis.Y, 14.0 * sign)
            .moved(Location((px, py, 21.45)))
        )
        stem = fast_cut(fast_fuse([pad, rib_x, rib_y]), [stem_top_cut])
        plunger_parts[sign] = stem

    # Build 4 internal gusseted shell-to-base M2 screw bosses (solid cylinders + lateral wall gussets)
    boss_solids = []
    boss_holes = []
    for bx, by in SHELL_SCREWS_FRONT:
        sign = 1.0 if bx > 0 else -1.0
        post = Cylinder(radius=2.35, height=8.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 2.00))
        )
        upper_collar = Cylinder(radius=2.95, height=6.65, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 3.55))
        )
        # Two-tier wall-anchor gusset (starts at Z=3.55 to clear base locating collar Z=3.30)
        with BuildSketch(Plane.XZ) as fin_wide_sk:
            BdPolygon(
                (bx, 3.55),
                (bx + 4.4 * sign, 3.55),
                (bx + 5.6 * sign, 5.50),
                (bx + 6.3 * sign, 7.50),
                (bx + 6.8 * sign, 10.20),
                (bx, 10.20),
                align=None,
            )
        fin_wide = extrude(fin_wide_sk.sketch, amount=2.80, both=True).moved(Location((0, by, 0)))
        with BuildSketch(Plane.XZ) as fin_core_sk:
            BdPolygon(
                (bx, 3.55),
                (bx + 5.8 * sign, 3.55),
                (bx + 6.6 * sign, 5.50),
                (bx + 7.2 * sign, 7.50),
                (bx + 7.6 * sign, 10.20),
                (bx, 10.20),
                align=None,
            )
        fin_core = extrude(fin_core_sk.sketch, amount=1.60, both=True).moved(Location((0, by, 0)))
        boss_solids.extend([post, upper_collar, fin_wide, fin_core])
        hole = Cylinder(radius=PILOT_HOLE_D / 2.0, height=7.00, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 1.90))
        )
        drain = Cylinder(radius=POWDER_DRAIN_D / 2.0, height=2.30, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 8.40))
        )
        boss_holes.extend([hole, drain])

    for bx, by in SHELL_SCREWS_REAR:
        sign = 1.0 if bx > 0 else -1.0
        post = Cylinder(radius=2.35, height=9.50, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 2.00))
        )
        upper_collar = Cylinder(radius=3.10, height=7.95, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 3.55))
        )
        with BuildSketch(Plane.XZ) as fin_wide_sk:
            BdPolygon(
                (bx, 3.55),
                (bx + 6.5 * sign, 3.55),
                (bx + 7.8 * sign, 6.00),
                (bx + 7.6 * sign, 9.00),
                (bx + 6.2 * sign, 11.50),
                (bx, 11.50),
                align=None,
            )
        fin_wide = extrude(fin_wide_sk.sketch, amount=3.60, both=True).moved(Location((0, by, 0)))
        with BuildSketch(Plane.XZ) as fin_core_sk:
            BdPolygon(
                (bx, 3.55),
                (bx + 7.8 * sign, 3.55),
                (bx + 8.9 * sign, 6.00),
                (bx + 8.4 * sign, 9.00),
                (bx + 7.6 * sign, 11.50),
                (bx, 11.50),
                align=None,
            )
        fin_core = extrude(fin_core_sk.sketch, amount=1.80, both=True).moved(Location((0, by, 0)))
        boss_solids.extend([post, upper_collar, fin_wide, fin_core])
        hole = Cylinder(radius=PILOT_HOLE_D / 2.0, height=8.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 1.90))
        )
        drain = Cylinder(radius=POWDER_DRAIN_D / 2.0, height=2.40, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((bx, by, 9.60))
        )
        boss_holes.extend([hole, drain])

    # Fuse trigger assemblies sequentially first, then fuse into body_sym + bosses into 1 single solid
    t_pos_asm = fast_fuse([t_pos, plunger_parts[1.0], hinge_parts[1.0]])
    t_neg_asm = fast_fuse([t_neg, plunger_parts[-1.0], hinge_parts[-1.0]])
    extra_add = []
    extra_cut = []

    if with_sidebuttons:
        # (1) Upper side-button PCB bosses at (-1.060, -10.600) and (+19.640, +18.490), flat at Z=23.500
        fx_u, fy_u = UPPER_BOSS_FRONT
        front_upper_post = Cylinder(
            radius=2.75, height=9.55, align=(Align.CENTER, Align.CENTER, Align.MIN)
        ).moved(Location((fx_u, fy_u, UPPER_PCB_Z)))
        # Keep trigger gap (Y=-12.89..-12.39) clear near roof and anchor with rearward spine + transverse roof cross-rib
        front_gap_clear = Box(8.0, 4.0, 6.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((fx_u, -14.1, 28.50))
        )
        front_roof_spine = Box(3.6, 6.2, 7.6, align=(Align.CENTER, Align.MIN, Align.MIN)).moved(
            Location((fx_u, -10.6, 25.80))
        )
        front_roof_cross = Box(7.4, 2.8, 4.9, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((fx_u, -9.0, 28.10))
        )
        front_upper_post = fast_cut(fast_fuse([front_upper_post, front_roof_spine, front_roof_cross]), [front_gap_clear])

        rx_u, ry_u = UPPER_BOSS_REAR
        rear_upper_post = Cylinder(
            radius=2.75, height=7.80, align=(Align.CENTER, Align.CENTER, Align.MIN)
        ).moved(Location((rx_u, ry_u, UPPER_PCB_Z)))
        # Slope top cleanly inside OP1 shoulder (33 deg around Y, 0.3+ mm inside outer skin)
        rear_top_cut = (
            Box(12.0, 10.0, 10.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
            .rotate(Axis.Y, 33.0)
            .moved(Location((rx_u, ry_u, 29.60)))
        )
        # Chunky full-height shoulder anchor block into +X wall (X=19.64..24.84, Y=16.59..20.39, Z=24.00..29.60)
        rear_side_gusset = Box(5.2, 3.8, 5.6, align=(Align.MIN, Align.CENTER, Align.MIN)).moved(
            Location((rx_u, ry_u, 24.00))
        )
        rear_upper_post = fast_cut(fast_fuse([rear_upper_post, rear_side_gusset]), [rear_top_cut])

        # Upper-PCB M2 self-tapping pilot holes (ID=1.84 mm) + lateral PA12 powder-drain vents
        extra_cut.append(
            Cylinder(radius=PILOT_HOLE_D / 2.0, height=5.50, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((fx_u, fy_u, UPPER_PCB_Z - 0.10))
            )
        )
        extra_cut.append(
            Cylinder(radius=POWDER_DRAIN_D / 2.0, height=4.50, align=(Align.CENTER, Align.CENTER, Align.MIN))
            .rotate(Axis.Y, -90.0)
            .moved(Location((fx_u, fy_u, 27.60)))
        )
        extra_cut.append(
            Cylinder(radius=PILOT_HOLE_D / 2.0, height=5.00, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((rx_u, ry_u, UPPER_PCB_Z - 0.10))
            )
        )
        extra_cut.append(
            Cylinder(radius=POWDER_DRAIN_D / 2.0, height=4.50, align=(Align.CENTER, Align.CENTER, Align.MIN))
            .rotate(Axis.Y, -90.0)
            .moved(Location((rx_u, ry_u, 27.20)))
        )

        # (2) OP1-arched, 3D-pillowed MB5 & MB4 thumb caps contoured to the curved +X shell wall
        mb5_cap = (
            _make_arch_thumb_cap(-14.60, dy=11.0, dz_full=3.80, x_back=-0.68, x_base=-0.22, x_peak=1.05)
            .rotate(Axis.Y, -6.13)
            .rotate(Axis.Z, -1.07)
            .moved(Location((27.18, -14.60, _sb_arch_z(-14.60))))
        )
        mb4_cap = (
            _make_arch_thumb_cap(-1.30, dy=11.0, dz_full=3.80, x_back=-0.68, x_base=-0.22, x_peak=1.05)
            .rotate(Axis.Y, -11.51)
            .rotate(Axis.Z, -1.61)
            .moved(Location((27.21, -1.30, _sb_arch_z(-1.30))))
        )
        # MB5 plunger sits directly inside arched MB5 paddle; MB4 plunger uses an L-stepped stem
        # anchored cleanly inside the higher arched MB4 paddle (Z=21.30..23.20, below UPPER_PCB_Z=23.50)
        # with its inward actuator foot (X=24.30..25.05, clear of slot_bot at X>=25.25) aligned to Y=[-2.10..+3.90], Z=[19.10..22.30].
        mb5_plunger = _make_rounded_yz_bar(-17.90, -14.10, 19.10, 21.90, MB5_PLUNGER_CENTER[0], 26.85, radius=0.45)
        mb4_stem = _make_rounded_yz_bar(-2.10, 3.90, 21.30, 23.20, 24.70, 26.90, radius=0.40)
        mb4_foot = _make_rounded_yz_bar(-2.10, 3.90, 19.10, 22.30, MB4_PLUNGER_CENTER[0], 25.05, radius=0.40)
        mb4_plunger = fast_fuse([mb4_stem, mb4_foot])

        extra_add.extend([front_upper_post, rear_upper_post, mb5_cap, mb4_cap, mb5_plunger, mb4_plunger])

        # (3) Curved living-hinge U-slots following the OP1 arch (0.90 mm slots, R=0.45 mm roots) + 1.20 mm divider
        slot_top = _make_curved_slot_cutter(+2.65, y0=-21.20, y1=7.70, half_w=0.45, x0=25.25, x1=31.60)
        slot_bot = _make_curved_slot_cutter(-2.65, y0=-21.20, y1=7.70, half_w=0.45, x0=25.25, x1=31.60)
        ang_mid = math.degrees(math.atan(_sb_arch_slope(-8.00)))
        slot_mid = (
            Box(6.35, 1.20, 6.20, align=(Align.MIN, Align.CENTER, Align.CENTER))
            .rotate(Axis.X, ang_mid)
            .moved(Location((25.25, -8.00, _sb_arch_z(-8.00))))
        )
        extra_cut.extend([slot_top, slot_bot, slot_mid])

    shell_full = fast_fuse([body_sym, t_pos_asm, t_neg_asm] + boss_solids + extra_add)
    # Trim any tiny artifact below SHELL_BOTTOM_Z and drill boss pilot holes / side-button slots
    shell_full = fast_cut(shell_full, [trim_bottom] + boss_holes + extra_cut)

    # Generate rounded-hexagon weight-reduction cutters
    hex_face = make_rounded_hex_face(across_flats=5.15, corner_r=0.75)
    pitch = 6.75  # minimum strut >= 1.60 mm (4 nozzle lines)
    dx_step = pitch
    dy_step = pitch * math.sqrt(3.0) / 2.0

    # (a) Top hump & rear palm deck (vertical Z cutters)
    top_hex_cutters = []
    # Deck half-width lookup keeping >= 4.5 mm solid perimeter & >= 6.0 mm solid spine behind hinges
    for row_idx, cy in enumerate(np.arange(-3.0, 44.0, dy_step)):
        x_off = (dx_step / 2.0) if (row_idx % 2 == 1) else 0.0
        # Smooth OP1 deck width curve
        if cy < 10.0:
            max_w = 15.0 + 0.20 * cy
        elif cy < 30.0:
            max_w = 17.0 + 0.08 * (cy - 10.0)
        else:
            max_w = 18.6 - 0.55 * (cy - 30.0)
        for cx in np.arange(-20.0, 20.1, dx_step):
            hx = cx + x_off
            if abs(hx) <= max_w:
                # Extra keepout near rear shell bosses (|X|~19.5, Y=36)
                if math.hypot(abs(hx) - 19.5, cy - 36.0) < 6.0:
                    continue
                if with_sidebuttons:
                    if math.hypot(hx - UPPER_BOSS_FRONT[0], cy - UPPER_BOSS_FRONT[1]) < 5.5:
                        continue
                    if math.hypot(hx - UPPER_BOSS_REAR[0], cy - UPPER_BOSS_REAR[1]) < 5.5:
                        continue
                prism = extrude(hex_face, amount=25.0).moved(Location((hx, cy, 17.0)))
                top_hex_cutters.append(prism)

    # (b) Rear-mid trigger paddles (3 clean hex cutouts per side behind click zone & ahead of hinge)
    trig_hex_centers = [
        (8.8, -26.5), (15.5, -26.5), (12.15, -20.6),
        (-8.8, -26.5), (-15.5, -26.5), (-12.15, -20.6),
    ]
    for hx, hy in trig_hex_centers:
        prism = extrude(hex_face, amount=22.0).moved(Location((hx, hy, 16.0)))
        top_hex_cutters.append(prism)

    # (c) Rear side walls (horizontal X cutters, preserving solid thumb/pinky grip Y=[-48..+5])
    side_hex_face = make_rounded_hex_face(across_flats=4.90, corner_r=0.70)
    side_pitch = 6.50
    side_dy = side_pitch
    side_dz = side_pitch * math.sqrt(3.0) / 2.0
    for r_i, cz in enumerate(np.arange(10.5, 22.0, side_dz)):
        y_off = (side_dy / 2.0) if (r_i % 2 == 1) else 0.0
        for cy_base in np.arange(9.5, 31.0, side_dy):
            cy = cy_base + y_off
            if cy > 30.0:
                continue
            # Keep safe margin from rear bosses (Y=36) & bottom skirt (Z<7) & top hump curvature
            if cz > 18.0 and cy > 26.0:
                continue
            prism_x = (
                extrude(side_hex_face, amount=72.0)
                .rotate(Axis.Y, 90.0)
                .moved(Location((-36.0, cy, cz)))
            )
            # Keep +X paddle frame and rear upper boss margin solid when side buttons are enabled
            if with_sidebuttons and cy < 14.5:
                mask_sides = Box(16.0, 12.0, 12.0).moved(Location((-29.0, cy, cz)))
            else:
                mask_sides = fast_fuse([
                    Box(16.0, 12.0, 12.0).moved(Location((-29.0, cy, cz))),
                    Box(16.0, 12.0, 12.0).moved(Location((29.0, cy, cz))),
                ])
            top_hex_cutters.append(prism_x & mask_sides)

    print(f"    Cutting {len(top_hex_cutters)} rounded-hexagon prisms...")
    shell_hex = fast_cut(shell_full, top_hex_cutters)
    print(f"    {variant_name} built in {time.time() - t0:.2f}s | valid={shell_hex.is_valid}, vol={shell_hex.volume:.1f} mm^3")
    return shell_hex, body_raw_sym


# ---------------------------------------------------------------------------
# 2. Build OP1 Skeletal Base
# ---------------------------------------------------------------------------
def build_op1_skeletal_base(body_sym, variant="r1pro"):
    """Build OP1-matched open-truss skeletal base frame for VXE R1 Pro ('r1pro') or R1 SE ('r1se')."""
    t0 = time.time()
    is_se = (variant == "r1se")
    base_name = "op1_skeletal_base_r1se" if is_se else "op1_skeletal_base"
    print(f"[Base] Building {base_name}...")

    rear_l = PCB_SE_BOSS_REAR_L if is_se else PCB_BOSS_REAR_L
    rear_r = PCB_SE_BOSS_REAR_R if is_se else PCB_BOSS_REAR_R
    ry_rear = rear_l[1]  # 14.108 for SE, 12.108 for Pro
    py_f = ry_rear - 5.308  # 8.80 for SE, 6.80 for Pro
    py_r = ry_rear + 5.292  # 19.40 for SE, 17.40 for Pro

    # Extract exact OP1 perimeter polygon at SHELL_BOTTOM_Z = 1.20 mm (from pre-USB-cut body_raw_sym)
    m_body = shape_to_trimesh(body_sym, tolerance=0.015)
    polys = extract_slice_polygons(m_body, SHELL_BOTTOM_Z)
    outer_poly = Polygon(unary_union(polys).exterior).buffer(0)
    inner_poly = Polygon(polys[0].exterior).buffer(0)
    # Enforce exact left-right symmetry and clean 0.08 mm tolerance on polygons
    outer_poly = unary_union([outer_poly, Polygon([(-x, y) for x, y in outer_poly.exterior.coords])]).buffer(0).simplify(0.08, preserve_topology=True)
    inner_poly = unary_union([inner_poly, Polygon([(-x, y) for x, y in inner_poly.exterior.coords])]).buffer(0).simplify(0.08, preserve_topology=True)

    # Outer base flange (Z = 0.00 .. 1.00 mm) matching OP1 silhouette
    rim_ring_poly = outer_poly.difference(outer_poly.buffer(-1.85)).buffer(0)
    # Inner locating step lip (Z = 0.90 .. 2.28 mm) sitting 0.40 mm inside shell inner wall at Z=1.20
    lip_ring_poly = inner_poly.buffer(-0.40).difference(inner_poly.buffer(-1.30)).buffer(0)

    inner_lip = fast_fuse([extrude(f, amount=1.38).moved(Location((0, 0, BASE_RIM_TOP_Z - 0.10))) for f in shapely_poly_to_faces(lip_ring_poly)])

    # Cut front USB-C cable corridor (X=[-6.2, +6.4], Y < -44.0, Z > 0.85)
    usb_lip_cut = Box(12.6, 20.0, 6.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((0.10, -54.0, 0.80))
    )
    inner_lip = fast_cut(inner_lip, [usb_lip_cut])

    # Build open-truss 2D skeletal frame (Z = 0.00 .. 1.35 mm)
    truss_polys = []

    def add_strut(p1, p2, width=2.1):
        truss_polys.append(LineString([p1, p2]).buffer(width / 2.0, cap_style=1))

    # 4 Skate pad circles (D=8.7 mm) & 4 Screw pad circles (D=6.2 mm)
    for sx, sy in SKATE_PADS:
        truss_polys.append(ShpPoint(sx, sy).buffer(4.35))
    for bx, by in SHELL_SCREWS_FRONT + SHELL_SCREWS_REAR:
        truss_polys.append(ShpPoint(bx, by).buffer(3.10))

    # Front PCB boss base pad & Under-switch base pads
    truss_polys.append(ShpPoint(*PCB_BOSS_FRONT).buffer(3.00))
    for sign in (1.0, -1.0):
        add_strut((sign * 14.4, -38.4), (sign * 14.4, -32.4), 1.6)
        add_strut((sign * 19.2, -38.4), (sign * 19.2, -32.4), 1.6)
        add_strut((sign * 14.4, -35.38), (sign * 19.2, -35.38), 2.0)

    # Scroll-wheel -X axle guide fork anchor pad & truss tie-ins (X=-5.30, Y=-35.20..-25.30)
    add_strut((-5.30, -35.20), (-5.30, -25.30), 2.8)
    add_strut((-5.30, -35.20), (-14.40, -35.38), 2.0)
    add_strut((-5.30, -35.20), (-16.50, -40.00), 2.0)
    add_strut((-5.30, -25.30), (-14.40, -32.40), 2.0)
    add_strut((-5.30, -25.30), (8.426, -17.167), 2.0)

    # Central sensor window perimeter frame
    if is_se:
        win_outer = Polygon([(-12.7, -10.8), (12.7, -10.8), (12.7, 21.3), (-12.7, 21.3)])
        win_inner = Polygon([(-10.7, -8.8), (10.7, -8.8), (10.7, 19.3), (-10.7, 19.3)])
    else:
        win_outer = Polygon([(-13.8, -10.5), (13.8, -10.5), (13.8, 20.5), (-13.8, 20.5)])
        win_inner = Polygon([(-11.8, -8.5), (11.8, -8.5), (11.8, 18.5), (-11.8, 18.5)])
    truss_polys.append(win_outer.difference(win_inner))

    # Rear lens-holder clamping pillar footprints (supporting the Z=1.60 bridge)
    for px in (rear_l[0], rear_r[0]):
        truss_polys.append(ShpPoint(px, py_f).buffer(2.75))
        truss_polys.append(ShpPoint(px, py_r).buffer(2.75))

    # Diagonal X-truss network linking perimeter, skates, bosses, and sensor frame
    add_strut((-17.5, -46.5), (-16.5, -40.0), 2.2)
    add_strut((17.5, -46.5), (16.5, -40.0), 2.2)
    add_strut((-16.5, -40.0), (-13.0, -50.5), 2.1)
    add_strut((16.5, -40.0), (13.0, -50.5), 2.1)
    add_strut((-16.5, -40.0), (-23.5, -35.0), 2.1)
    add_strut((16.5, -40.0), (23.5, -35.0), 2.1)
    add_strut((-14.4, -32.4), (-23.2, -18.0), 2.0)
    add_strut((14.4, -32.4), (23.2, -18.0), 2.0)

    wx_in, wy_in_f = (-10.7, -8.8) if is_se else (-11.8, -8.5)
    wx_frame = 11.9 if is_se else 13.0
    wy_frame_f = -9.8 if is_se else -9.5
    wy_frame_r = 20.5 if is_se else 19.7
    add_strut((-14.4, -32.4), (wx_in, wy_in_f), 2.1)
    add_strut((14.4, -32.4), (-wx_in, wy_in_f), 2.1)
    add_strut((-16.5, -40.0), (8.426, -17.167), 2.1)
    add_strut((16.5, -40.0), (8.426, -17.167), 2.1)
    add_strut((8.426, -17.167), (-wx_in, wy_in_f), 2.1)
    add_strut((8.426, -17.167), (wx_in, wy_in_f), 2.1)
    add_strut((-wx_frame, wy_frame_f), (-23.6, -5.0), 2.1)
    add_strut((wx_frame, wy_frame_f), (23.6, -5.0), 2.1)

    # Mid & Rear trusses
    add_strut((rear_r[0], py_f), (-25.8, 12.0), 2.1)
    add_strut((rear_l[0], py_f), (25.8, 12.0), 2.1)
    add_strut((rear_r[0], py_r), (-26.5, 22.0), 2.1)
    add_strut((rear_l[0], py_r), (26.5, 22.0), 2.1)
    add_strut((-wx_frame, wy_frame_r), (-19.5, 36.0), 2.1)
    add_strut((wx_frame, wy_frame_r), (19.5, 36.0), 2.1)
    add_strut((-19.5, 36.0), (-25.0, 36.0), 2.2)
    add_strut((19.5, 36.0), (25.0, 36.0), 2.2)
    add_strut((-19.5, 36.0), (-15.5, 44.0), 2.2)
    add_strut((19.5, 36.0), (15.5, 44.0), 2.2)
    add_strut((-15.5, 44.0), (-12.5, 50.0), 2.1)
    add_strut((15.5, 44.0), (12.5, 50.0), 2.1)
    add_strut((-15.5, 44.0), (0.0, 38.0), 2.0)
    add_strut((15.5, 44.0), (0.0, 38.0), 2.0)
    bx_mid = 9.5 if is_se else 10.0
    by_mid_tgt = 25.0 if is_se else 24.0
    add_strut((-bx_mid, wy_frame_r), (0.0, by_mid_tgt), 2.0)
    add_strut((bx_mid, wy_frame_r), (0.0, by_mid_tgt), 2.0)

    # Rear lightweight battery frame (positioned cleanly behind rear sensor skate pad)
    bat_y0, bat_y1 = (27.0, 41.5) if is_se else (26.0, 40.5)
    bat_outer = Polygon([(-8.5, bat_y0), (8.5, bat_y0), (8.5, bat_y1), (-8.5, bat_y1)])
    bat_hole = Polygon([(-6.2, bat_y0 + 2.2), (6.2, bat_y0 + 2.2), (6.2, bat_y1 - 2.2), (-6.2, bat_y1 - 2.2)])
    truss_polys.append(bat_outer.difference(bat_hole))
    # Zip-tie / strap struts flanking battery tray
    add_strut((-8.5, 0.5 * (bat_y0 + bat_y1)), (-19.5, 36.0), 2.0)
    add_strut((8.5, 0.5 * (bat_y0 + bat_y1)), (19.5, 36.0), 2.0)

    # Dedicated flat Z=0.00 dot-skate zones: 4+ front dots, 4+ rear dots, + 2 sensor dots (front & rear of sensor)
    front_band = outer_poly.difference(outer_poly.buffer(-8.6)).intersection(
        Polygon([(-30.0, -60.0), (30.0, -60.0), (30.0, -42.5), (-30.0, -42.5)])
    )
    for bx, by in SHELL_SCREWS_FRONT:
        front_band = front_band.difference(ShpPoint(bx, by).buffer(3.25))
    rear_band = outer_poly.difference(outer_poly.buffer(-9.0)).intersection(
        Polygon([(-30.0, 39.5), (30.0, 39.5), (30.0, 60.0), (-30.0, 60.0)])
    )
    for bx, by in SHELL_SCREWS_REAR:
        rear_band = rear_band.difference(ShpPoint(bx, by).buffer(3.25))

    sens_y_f = -13.3 if is_se else -13.0
    sens_y_r = 23.8 if is_se else 23.0
    sensor_pads = unary_union([
        ShpPoint(0.0, sens_y_f).buffer(4.15),
        ShpPoint(0.0, sens_y_r).buffer(4.15),
    ])
    add_strut((0.0, sens_y_f), (-4.0, wy_frame_f), 2.0)
    add_strut((0.0, sens_y_f), (4.0, wy_frame_f), 2.0)
    add_strut((0.0, sens_y_r), (-4.0, wy_frame_r), 2.0)
    add_strut((0.0, sens_y_r), (4.0, wy_frame_r), 2.0)

    # Merge truss + skate zones cleanly inside outer_poly (clear of sensor window & battery cutout)
    truss_union = unary_union(truss_polys).intersection(outer_poly).buffer(0)
    truss_union = truss_union.difference(win_inner).difference(bat_hole).buffer(0)
    skate_zones_poly = unary_union([front_band, rear_band, sensor_pads]).intersection(outer_poly).difference(win_inner).difference(bat_hole).buffer(0)
    bottom_plate_poly = unary_union([rim_ring_poly, truss_union, skate_zones_poly]).buffer(0).simplify(0.05, preserve_topology=True)
    bottom_plate_solids = [extrude(f, amount=BASE_RIM_TOP_Z) for f in shapely_poly_to_faces(bottom_plate_poly)]
    truss_upper = truss_union.intersection(inner_poly.buffer(-0.45)).buffer(0)
    truss_solids = [extrude(f, amount=0.35).moved(Location((0, 0, BASE_RIM_TOP_Z - 0.12))) for f in shapely_poly_to_faces(truss_upper)]

    # 3D structural pillars & PCB supports
    extra_solids = []

    # (a) Front-Left PCB standoff at (+8.426, -17.167), top at Z = 6.200 mm
    fx, fy = PCB_BOSS_FRONT
    extra_solids.append(
        Cylinder(radius=2.45, height=5.400, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((fx, fy, 0.80))
        )
    )
    extra_solids.append(
        Box(2.0, 5.4, 2.8, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(Location((fx, fy, 0.80)))
    )

    # (b) Dual Under-Switch PCB cradles flanking switch solder pins (center X=±16.85)
    for sign in (1.0, -1.0):
        r_in = Box(1.45, 6.00, 5.400, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((sign * 14.40, -35.382, 0.80))
        )
        r_out = Box(1.45, 6.00, 5.400, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((sign * 19.20, -35.382, 0.80))
        )
        bridge = Box(6.20, 3.20, 2.200, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((sign * 16.80, -35.382, 0.80))
        )
        extra_solids.extend([r_in, r_out, bridge])

    # (b2) Vertical -X Scroll-Wheel Axle Guide U-Fork (rises through open PCB scroll slot at X=-5.90..-4.70)
    # Captures D=3.00 mm axle (Y=-30.25, Z=15.60..18.60) front-to-back inside a 3.50 mm U-slot (floor Z=12.20 for MMB travel)
    with BuildSketch(Plane.YZ) as fork_sk:
        BdPolygon(
            (-34.80, 0.80),
            (-25.70, 0.80),
            (-25.70, 15.80),
            (-27.00, 18.80),
            (-28.15, 18.80),
            (-28.50, 17.90),
            (-28.50, 12.20),
            (-32.00, 12.20),
            (-32.00, 17.90),
            (-32.35, 18.80),
            (-33.50, 18.80),
            (-34.80, 15.80),
            align=None,
        )
    scroll_fork = extrude(fork_sk.sketch, amount=1.20).moved(Location((-5.90, 0.0, 0.0)))
    scroll_fork_rib = Box(2.40, 8.60, 4.40, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((-5.30, -30.25, 0.80))
    )
    extra_solids.extend([scroll_fork, scroll_fork_rib])

    # (c) Rear Lens-Holder clamping bridges leaving open Z=[0.00..1.60] pocket beneath for lens holder wings
    bridge_holes = []
    for rx, ry in (rear_l, rear_r):
        p1 = Cylinder(radius=2.35, height=2.30, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((rx, py_f, 0.80))
        )
        p2 = Cylinder(radius=2.35, height=2.30, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((rx, py_r, 0.80))
        )
        span = Box(7.40, 12.80, 1.50, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((rx, ry, 1.60))
        )
        collar_cut = Cylinder(radius=2.65, height=5.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((rx, ry, 0.50))
        )
        extra_solids.extend([p1, p2, span])
        bridge_holes.append(collar_cut)

    # (d) 4 Shell screw mount posts (Z=0.80..1.90 mm) + self-centering locating collars (Z=1.80..3.30 mm, 0.88 mm wall, ID=5.14 mm)
    screw_cuts = []
    for bx, by in SHELL_SCREWS_FRONT + SHELL_SCREWS_REAR:
        extra_solids.append(
            Cylinder(radius=2.60, height=1.10, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((bx, by, 0.80))
            )
        )
        extra_solids.append(
            Cylinder(radius=3.35, height=0.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((bx, by, 1.80))
            )
        )
        extra_solids.append(
            Cylinder(radius=3.45, height=1.35, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((bx, by, 1.95))
            )
        )
        screw_cuts.append(
            Cylinder(radius=2.57, height=3.00, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((bx, by, 1.90))
            )
        )
        screw_cuts.append(
            Cylinder(radius=CLEARANCE_HOLE_D / 2.0, height=3.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((bx, by, -0.5))
            )
        )
        screw_cuts.append(
            Cylinder(radius=COUNTERBORE_D / 2.0, height=COUNTERBORE_DEPTH + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
                Location((bx, by, -0.1))
            )
        )

    # Front PCB boss pilot hole (Z = 0.80 .. 6.40) + PA12 bottom powder-drain vent
    screw_cuts.append(
        Cylinder(radius=PILOT_HOLE_D / 2.0, height=5.60, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((fx, fy, 0.80))
        )
    )
    screw_cuts.append(
        Cylinder(radius=POWDER_DRAIN_D / 2.0, height=1.80, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((fx, fy, -0.50))
        )
    )

    # Fuse base and cut holes + sensor clear window + lens-holder lateral wing slots
    base_plate = fast_fuse(bottom_plate_solids)
    base_plate = fast_cut(base_plate, [Box(12.6, 20.0, 5.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(Location((0.10, -54.0, 0.85)))])
    base_solid = fast_fuse([base_plate, inner_lip] + truss_solids + extra_solids)
    z_floor_trim = Box(100, 150, 10, align=(Align.CENTER, Align.CENTER, Align.MAX)).moved(Location((0, 0, 0.0)))
    if is_se:
        sensor_clear = Box(21.4, 28.1, 6.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((0.0, 5.25, -0.5))
        )
        wing_slot_l = Box(11.0, 5.8, 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((13.2, ry_rear, -0.40))
        )
        wing_slot_r = Box(11.0, 5.8, 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((-13.5, ry_rear, -0.40))
        )
    else:
        sensor_clear = Box(23.6, 27.0, 6.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((0.0, 5.00, -0.5))
        )
        wing_slot_l = Box(9.5, 5.8, 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((14.0, ry_rear, -0.40))
        )
        wing_slot_r = Box(9.5, 5.8, 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((-14.3, ry_rear, -0.40))
        )
    base_solid = fast_cut(base_solid, [z_floor_trim, sensor_clear, wing_slot_l, wing_slot_r] + bridge_holes + screw_cuts)

    print(f"    {base_name} built in {time.time() - t0:.2f}s | valid={base_solid.is_valid}, vol={base_solid.volume:.1f} mm^3")
    return base_solid


# ---------------------------------------------------------------------------
# 3. Build PAW3395 Lens Holders (VXE R1 Pro & VXE R1 SE)
# ---------------------------------------------------------------------------
def build_paw3395_lens_holder(variant="r1pro"):
    """Build bottom-up self-clamping optical lens holder for R1 Pro ('r1pro') or R1 SE ('r1se')."""
    t0 = time.time()
    is_se = (variant == "r1se")
    holder_name = "paw3395se_lens_holder" if is_se else "paw3395_lens_holder"
    print(f"[Lens] Building {holder_name}...")

    if is_se:
        # R1 SE Lens (Solid 11) in Master Frame: X=[-8.00, +8.00], Y=[-6.05, +16.50], Z=[3.200, 13.08]
        rear_l, rear_r = PCB_SE_BOSS_REAR_L, PCB_SE_BOSS_REAR_R
        ry_rear = rear_l[1]
        cradle_outer = Box(19.20, 25.40, 4.40, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((0.0, 5.250, LENS_HOLDER_Z0))
        )
        wing_l = Box(8.8, 4.6, 1.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((12.8, ry_rear, LENS_HOLDER_Z0))
        )
        wing_r = Box(8.8, 4.6, 1.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((-13.1, ry_rear, LENS_HOLDER_Z0))
        )
        lens_pocket = Box(16.80, 23.20, 5.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((0.0, 5.250, 3.15))
        )
        with BuildSketch(Plane.XY) as opt_sk:
            with Locations(LENS_OPTICAL_CENTER_SE):
                SlotOverall(width=19.6, height=10.4, rotation=90)
        opt_cut = extrude(opt_sk.sketch, amount=5.0).moved(Location((0, 0, -0.5)))
        weight_cuts = []
    else:
        # R1 Pro Lens (Open-Front U-Cradle compatible with both real PCB lens & STEP Solid 11, fits 24.4x25.5 blue base window)
        rear_l, rear_r = PCB_BOSS_REAR_L, PCB_BOSS_REAR_R
        ry_rear = rear_l[1]
        cradle_outer = Box(22.80, 24.20, 3.55, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((0.0, 5.450, LENS_HOLDER_Z0))
        )
        wing_l = Box(7.4, 4.6, 1.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((13.8, ry_rear, LENS_HOLDER_Z0))
        )
        wing_r = Box(7.4, 4.6, 1.20, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((-14.1, ry_rear, LENS_HOLDER_Z0))
        )
        lens_pocket = Box(20.40, 25.00, 5.0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
            Location((0.0, 3.950, 2.15))
        )
        with BuildSketch(Plane.XY) as opt_sk:
            with Locations(LENS_OPTICAL_CENTER):
                SlotOverall(width=16.0, height=10.4, rotation=90)
        opt_cut = extrude(opt_sk.sketch, amount=5.0).moved(Location((0, 0, -0.5)))
        weight_cuts = []

    # 2 Integrated Rear PCB standoffs rising from Z=0.25 to Z=6.200 mm (OD=4.80 mm)
    standoff_l = Cylinder(radius=2.40, height=6.200 - LENS_HOLDER_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((rear_l[0], rear_l[1], LENS_HOLDER_Z0))
    )
    standoff_r = Cylinder(radius=2.40, height=6.200 - LENS_HOLDER_Z0, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((rear_r[0], rear_r[1], LENS_HOLDER_Z0))
    )
    holder = fast_fuse([cradle_outer, wing_l, wing_r, standoff_l, standoff_r])

    # 2 Rear M2 self-tapping pilot holes (D=1.84 mm, Z=1.10..6.60) + PA12 bottom powder-drain vents
    pilot_l = Cylinder(radius=PILOT_HOLE_D / 2.0, height=5.5, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((rear_l[0], rear_l[1], 1.10))
    )
    pilot_r = Cylinder(radius=PILOT_HOLE_D / 2.0, height=5.5, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((rear_r[0], rear_r[1], 1.10))
    )
    drain_l = Cylinder(radius=POWDER_DRAIN_D / 2.0, height=2.1, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((rear_l[0], rear_l[1], -0.50))
    )
    drain_r = Cylinder(radius=POWDER_DRAIN_D / 2.0, height=2.1, align=(Align.CENTER, Align.CENTER, Align.MIN)).moved(
        Location((rear_r[0], rear_r[1], -0.50))
    )

    holder = fast_cut(holder, [lens_pocket, opt_cut, pilot_l, pilot_r, drain_l, drain_r] + weight_cuts)
    print(f"    {holder_name} built in {time.time() - t0:.2f}s | valid={holder.is_valid}, vol={holder.volume:.1f} mm^3")
    return holder


# ---------------------------------------------------------------------------
# Main Export Pipeline
# ---------------------------------------------------------------------------
def main():
    os.makedirs(STEP_DIR, exist_ok=True)
    os.makedirs(STL_DIR, exist_ok=True)

    op1 = import_step(OP1_STEP)
    pcb = import_step(PCB_STEP)
    pcb_se = import_step(PCB_SE_STEP)

    shell_solid, body_sym = build_op1_hex_shell(op1.solids(), with_sidebuttons=False, hinge_thickness=0.85)
    shell_sb_solid, _ = build_op1_hex_shell(op1.solids(), with_sidebuttons=True, hinge_thickness=0.85)
    shell_fdm_solid, _ = build_op1_hex_shell(op1.solids(), with_sidebuttons=False, hinge_thickness=1.02, variant_suffix="_fdm")
    shell_sb_fdm_solid, _ = build_op1_hex_shell(op1.solids(), with_sidebuttons=True, hinge_thickness=1.02, variant_suffix="_fdm")
    base_solid = build_op1_skeletal_base(body_sym, variant="r1pro")
    lens_solid = build_paw3395_lens_holder(variant="r1pro")
    base_se_solid = build_op1_skeletal_base(body_sym, variant="r1se")
    lens_se_solid = build_paw3395_lens_holder(variant="r1se")

    parts = {
        "op1_hex_shell": shell_solid,
        "op1_hex_shell_sidebuttons": shell_sb_solid,
        "op1_hex_shell_fdm": shell_fdm_solid,
        "op1_hex_shell_sidebuttons_fdm": shell_sb_fdm_solid,
        "op1_skeletal_base": base_solid,
        "paw3395_lens_holder": lens_solid,
        "op1_skeletal_base_r1se": base_se_solid,
        "paw3395se_lens_holder": lens_se_solid,
    }

    print("\nExporting STEP & watertight binary STL files...")
    vols_cm3 = {}
    for name, solid in parts.items():
        step_path = os.path.join(STEP_DIR, f"{name}.step")
        stl_path = os.path.join(STL_DIR, f"{name}.stl")
        export_step(solid, step_path)

        mesh = shape_to_trimesh(solid, tolerance=0.012)
        mesh.export(stl_path, file_type="stl")
        vol_cm3 = mesh.volume / 1000.0
        vols_cm3[name] = vol_cm3
        mass_pla = vol_cm3 * 1.24
        print(
            f"  {name:26s}: watertight={mesh.is_watertight}, consistent={mesh.is_winding_consistent}, "
            f"vol={vol_cm3:.2f} cm^3 (~{mass_pla:.2f}g PLA+), tris={len(mesh.faces)}"
        )

    base_lens = vols_cm3["op1_skeletal_base"] + vols_cm3["paw3395_lens_holder"]
    tot_std = vols_cm3["op1_hex_shell"] + base_lens
    tot_sb = vols_cm3["op1_hex_shell_sidebuttons"] + base_lens
    base_lens_se = vols_cm3["op1_skeletal_base_r1se"] + vols_cm3["paw3395se_lens_holder"]
    tot_se_std = vols_cm3["op1_hex_shell"] + base_lens_se
    tot_se_sb = vols_cm3["op1_hex_shell_sidebuttons"] + base_lens_se
    print(f"  TOTAL R1 PRO KIT (Standard)     : {tot_std:.2f} cm^3 (~{tot_std * 1.24:.2f}g PLA+ / ~{tot_std * 1.05:.2f}g ABS/PA)")
    print(f"  TOTAL R1 PRO KIT (Side Buttons) : {tot_sb:.2f} cm^3 (~{tot_sb * 1.24:.2f}g PLA+ / ~{tot_sb * 1.05:.2f}g ABS/PA)")
    print(f"  TOTAL R1 SE  KIT (Standard)     : {tot_se_std:.2f} cm^3 (~{tot_se_std * 1.24:.2f}g PLA+ / ~{tot_se_std * 1.05:.2f}g ABS/PA)")
    print(f"  TOTAL R1 SE  KIT (Side Buttons) : {tot_se_sb:.2f} cm^3 (~{tot_se_sb * 1.24:.2f}g PLA+ / ~{tot_se_sb * 1.05:.2f}g ABS/PA)")

    def _shifted_pcb_meshes(step_doc):
        out = []
        for idx, ps in enumerate(step_doc.solids()):
            ps_shifted = ps.moved(Location((0, DY_PCB, DZ_PCB)))
            pm = shape_to_trimesh(ps_shifted, tolerance=0.02)
            pm.visual.face_colors = [30, 130, 60, 255] if idx == 0 else [180, 180, 190, 255]
            out.append((f"pcb_solid_{idx}", pm))
        return out

    pcb_pro_meshes = _shifted_pcb_meshes(pcb)
    pcb_se_meshes = _shifted_pcb_meshes(pcb_se)

    base_pro_m = shape_to_trimesh(base_solid, tolerance=0.02)
    base_pro_m.visual.face_colors = [220, 90, 40, 255]
    lens_pro_m = shape_to_trimesh(lens_solid, tolerance=0.02)
    lens_pro_m.visual.face_colors = [35, 165, 150, 255]

    base_se_m = shape_to_trimesh(base_se_solid, tolerance=0.02)
    base_se_m.visual.face_colors = [220, 90, 40, 255]
    lens_se_m = shape_to_trimesh(lens_se_solid, tolerance=0.02)
    lens_se_m.visual.face_colors = [35, 165, 150, 255]

    # Visual battery body for GLB preview: rotated stock FPZ 502540 (44 x 25 x 5 mm incl. Kapton BMS) at [0.0, 23.0, 16.5]
    bat_502540_mesh = trimesh.creation.box(extents=[44.0, 25.0, 5.0])
    bat_502540_mesh.apply_translation([0.0, 23.0, 16.5])
    bat_502540_mesh.visual.face_colors = [200, 205, 215, 255]

    # Visual T-shaped DM119-KEY daughterboard dummy (from FCC photos) for sidebuttons GLB previews
    sb_spine_m = trimesh.creation.box(extents=[6.8, 43.0, 0.8])
    sb_spine_m.apply_translation([16.8 + 3.4, -22.0 + 21.5, 22.7 + 0.4])
    sb_toptab_m = trimesh.creation.box(extents=[7.5, 6.0, 0.8])
    sb_toptab_m.apply_translation([10.5 + 3.75, -25.0 + 3.0, 22.7 + 0.4])
    sb_arm_m = trimesh.creation.box(extents=[21.3, 5.8, 0.8])
    sb_arm_m.apply_translation([-3.8 + 10.65, -13.5 + 2.9, 22.7 + 0.4])
    sb_con2_m = trimesh.creation.box(extents=[8.0, 5.5, 2.5])
    sb_con2_m.apply_translation([5.0 + 4.0, -7.5 + 2.75, 20.2 + 1.25])
    sb_sw5_m = trimesh.creation.box(extents=[6.2, 6.8, 5.1])
    sb_sw5_m.apply_translation([18.0 + 3.1, -19.4 + 3.4, 17.6 + 2.55])
    sb_sw4_m = trimesh.creation.box(extents=[6.2, 6.8, 5.1])
    sb_sw4_m.apply_translation([18.0 + 3.1, -2.5 + 3.4, 17.6 + 2.55])
    sb_dummy_mesh = trimesh.util.concatenate([sb_spine_m, sb_toptab_m, sb_arm_m, sb_con2_m, sb_sw5_m, sb_sw4_m])
    sb_dummy_mesh.visual.face_colors = [40, 45, 55, 220]

    for shell_key, b_key, b_m, l_key, l_m, pcbs, glb_name in [
        ("op1_hex_shell", "op1_skeletal_base", base_pro_m, "paw3395_lens_holder", lens_pro_m, pcb_pro_meshes, "assembly_preview_with_pcb.glb"),
        ("op1_hex_shell_sidebuttons", "op1_skeletal_base", base_pro_m, "paw3395_lens_holder", lens_pro_m, pcb_pro_meshes, "assembly_preview_sidebuttons.glb"),
        ("op1_hex_shell_sidebuttons", "op1_skeletal_base_r1se", base_se_m, "paw3395se_lens_holder", lens_se_m, pcb_se_meshes, "assembly_preview_r1se_sidebuttons.glb"),
    ]:
        scene = trimesh.Scene()
        sm = shape_to_trimesh(parts[shell_key], tolerance=0.02)
        sm.visual.face_colors = [45, 55, 72, 180]
        scene.add_geometry(sm, node_name=shell_key)
        scene.add_geometry(b_m, node_name=b_key)
        scene.add_geometry(l_m, node_name=l_key)
        scene.add_geometry(bat_502540_mesh, node_name="battery_502540")
        if "sidebuttons" in shell_key:
            scene.add_geometry(sb_dummy_mesh, node_name="sidebutton_pcb_dummy")
        for n_name, pm in pcbs:
            scene.add_geometry(pm, node_name=n_name)
        glb_path = os.path.join(STL_DIR, glb_name)
        scene.export(glb_path)
        print(f"Exported GLB preview: {glb_path}")


if __name__ == "__main__":
    main()
