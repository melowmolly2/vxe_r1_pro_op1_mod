# VXE R1 Pro → OP1 8k Ultralight Hex Mod Kit

Built and verified a modular printable conversion kit adapting the **VXE R1 Pro** internals into an **Endgame Gear OP1 8k** shape (`118.6 × 60.5 × 37.3 mm`, rounded-hexagon cutouts, open-truss skeletal base, and bottom-clamping PAW3395 lens holder), with **two interchangeable upper shell options**:
- **Ultralight Shell (`op1_hex_shell`)** — side buttons deleted (`11.56 g` PLA+).
- **Side-Button Shell (`op1_hex_shell_sidebuttons`)** — includes VXE R1 upper daughterboard mounts and integrated opposing-hinge **OP1-arched, 3D-pillowed MB4/MB5 thumb paddles** (`12.01 g` PLA+).

---

## Kit Overview & Rendered Verification

![Overview of the 3-part OP1 hex shell, skeletal base, and PAW3395 lens holder](renders/overview_3part_kit.png)

| Part | STEP (B-Rep) | STL (Watertight Binary) | Volume | PLA+ (1.24 g/cm³) | ABS/PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **OP1 Hex Shell (Ultralight)** | [op1_hex_shell.step](step/op1_hex_shell.step) | [op1_hex_shell.stl](stl/op1_hex_shell.stl) | 9.32 cm³ | 11.56 g | 9.79 g |
| **OP1 Hex Shell (Side Buttons)** | [op1_hex_shell_sidebuttons.step](step/op1_hex_shell_sidebuttons.step) | [op1_hex_shell_sidebuttons.stl](stl/op1_hex_shell_sidebuttons.stl) | 9.69 cm³ | 12.01 g | 10.17 g |
| **Skeletal Base** | [op1_skeletal_base.step](step/op1_skeletal_base.step) | [op1_skeletal_base.stl](stl/op1_skeletal_base.stl) | 3.04 cm³ | 3.77 g | 3.19 g |
| **PAW3395 Lens Holder** | [paw3395_lens_holder.step](step/paw3395_lens_holder.step) | [paw3395_lens_holder.stl](stl/paw3395_lens_holder.stl) | 1.11 cm³ | 1.38 g | 1.17 g |
| **Total Kit (Ultralight)** | — | [assembly_preview_with_pcb.glb](stl/assembly_preview_with_pcb.glb) | **13.48 cm³** | **16.71 g** | **14.15 g** |
| **Total Kit (Side Buttons)** | — | [assembly_preview_sidebuttons.glb](stl/assembly_preview_sidebuttons.glb) | **13.84 cm³** | **17.17 g** | **14.54 g** |

---

## Side-Button Thumb-Paddle Variant (`op1_hex_shell_sidebuttons`)

![Side-button shell variant showing OP1-arched 3D-pillowed +X MB4/MB5 thumb paddles, horizontal hinge slices, and Z=23.50 mm upper PCB bosses](renders/sidebuttons_variant_check.png)

- **Upper Side-Button PCB Mounts:** Two ceiling screw bosses (`OD = 4.20 mm`, `ID = 1.88 mm` M2 pilot holes) at **`(-1.060, -10.600)`** (front) and **`(+19.640, +18.490)`** (rear, braced into the right shoulder wall below the hex grid) with flat mounting seats at **`Z = 23.500 mm`**.
- **OP1-Arched, Ergonomic MB4/MB5 Thumb Paddles (`+X` Thumb Wall):**
  - Contoured smoothly along OP1 8k's parabolic side-button curve (`z_arch(y) = 23.15 - 0.0068 × (y - 4.0)²` derived from `OP1_Shell_NEW.stp`) with **3D-pillowed elliptical dome caps** (`+1.05 mm` crest) matched to the curved `+X` shell wall.
  - **MB5 (Front):** Living hinge at `Y = -21.20 mm`, inward plunger pad at `(+24.300, -16.000, +20.500) mm` (`Y = [-17.90..-14.10], Z = [19.10..21.90]`).
  - **MB4 (Rear):** Living hinge at `Y = +7.70 mm` (`~3.8 mm` flex neck matching MB5), L-stepped internal plunger connecting cleanly from the raised arch paddle down to `(+24.300, +0.900, +20.700) mm` (`Y = [-2.10..+3.90], Z = [19.10..22.30]`).
  - Framed by curved `0.60 mm` top/bottom U-slots following `z_arch(y) ± 2.50 mm` (`R = 0.30 mm` rounded hinge roots) and a `0.85 mm` divider gap perpendicular to the arch at `Y = -8.00 mm`.
  - Shares the exact `op1_skeletal_base`, `paw3395_lens_holder`, and `Z = 14.080 mm` LMB/RMB click geometry (`+0.45 g` vs. the ultralight shell).

---

## Internal Hardware Fitment & Cross-Sections

![Ghosted OP1 shell showing VXE R1 Pro PCB, switches, rotary encoder, scroll wheel, and PAW3395 lens fitment](renders/internal_pcb_fitment.png)

![True 2D CAD cross-section verification at X=0 centerline, X=+16.85 LMB plunger/switch, and Y=+12.11 rear clamping stack](renders/cross_sections_check.png)

### Key Design & Fitment Highlights
- **True VXE R1 Pro Mounting:** Uses the exact VXE R1 Pro PCB hole layout from `vxe-r1-pro-pcb.step` (`(+8.43, -17.17)` front boss on the skeletal base; `(+15.27, +12.11)` and `(-15.73, +12.11)` rear standoffs integrated into `paw3395_lens_holder`, all flat at `Z = 6.200 mm`).
- **Zero-Collision Alignment (`DY_PCB = +2.50 mm`, `DZ_PCB = +6.20 mm`, `DZ_OP1 = +0.80 mm`):** Unscaled OP1 8k outer shape (`37.27 mm` height) with `1.054 mm` B-Rep clearance over the Rotary Encoder, `0.562 mm` clearance on the `-X` PCB side wing, a lengthened `X = [-4.15, +4.15], Y = [-46.0, -18.0]` scroll slot compatible with both the stock 22 mm wheel and `scroll-20mm.obj`, and an unobstructed front USB-C arch tunnel.
- **Tuned 0.4 mm FDM Engineering:** `0.95–1.10 mm` living-hinge straps recessed under the outer trigger split seam, `14.080 mm` click plungers (`0.08 mm` pre-travel over the `14.000 mm` switch tops), dual under-switch PCB support rails with central solder-pin clearance channels, 4 corner dot-skate pads (`Z = 0.000 mm`), and 4 bottom screw counterbores (`D = 4.60 mm`) outside the skates.
- **Verification Results ([verify_and_render.py](cad/verify_and_render.py)):**
  - All 4 `.step` files valid (`1 solid` each); all 4 `.stl` files `watertight=True` and `is_winding_consistent=True`.
  - Pairwise `manifold3d` boolean intersections across both kit assemblies (`op1_hex_shell` & `op1_hex_shell_sidebuttons` vs. base and lens holder) = **`0.0000 mm³`**.
  - Boolean intersections across all 4 printed parts against all 12 solids of `vxe-r1-pro-pcb.step` + `scroll-20mm.obj` = **`0.0000 mm³`**.
  - Critical dimensions verified in spec: LMB/RMB plungers `Z = 14.080 mm`, upper PCB boss seats `Z = 23.500 mm`, MB4/MB5 inward plunger tips `X = 24.300 mm`, main PCB bosses `Z = 6.200 mm`, optical window & USB-C corridor = **`0.0000 mm³`** obstruction.

Print settings and the 7-screw (ultralight) / 9-screw (side-button) assembly guide are documented in [README.md](README.md).
