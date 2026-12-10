# VXE R1 Pro & R1 SE → OP1 8k Ultralight Hex Mod Kit

Built and verified a modular printable conversion kit adapting both **VXE R1 Pro** and **VXE R1 SE** internals into an **Endgame Gear OP1 8k** shape (`118.6 × 60.5 × 37.3 mm`, rounded-hexagon cutouts, open-truss skeletal bases, and bottom-clamping lens holders), with **two interchangeable upper shell options** and **PCB-specific base/lens pairs**:
- **Ultralight Shell (`op1_hex_shell`)** — side buttons deleted (`12.23 g` PLA+ / `10.35 g` PA12).
- **Side-Button Shell (`op1_hex_shell_sidebuttons`)** — includes VXE R1 upper daughterboard mounts and integrated opposing-hinge **OP1-arched, 3D-pillowed MB4/MB5 thumb paddles** (`12.98 g` PLA+ / `10.99 g` PA12).

---

## Kit Overview & Rendered Verification

![Overview of the 3-part OP1 hex shell, skeletal base, and PAW3395 lens holder](renders/overview_3part_kit.png)

| Part | STEP (B-Rep) | STL (Watertight Binary) | Volume | PLA+ (1.24 g/cm³) | ABS/PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **OP1 Hex Shell (Ultralight)** | [op1_hex_shell.step](step/op1_hex_shell.step) | [op1_hex_shell.stl](stl/op1_hex_shell.stl) | 9.86 cm³ | 12.23 g | 10.35 g |
| **OP1 Hex Shell (Side Buttons)** | [op1_hex_shell_sidebuttons.step](step/op1_hex_shell_sidebuttons.step) | [op1_hex_shell_sidebuttons.stl](stl/op1_hex_shell_sidebuttons.stl) | 10.47 cm³ | 12.98 g | 10.99 g |
| **Skeletal Base (R1 Pro)** | [op1_skeletal_base.step](step/op1_skeletal_base.step) | [op1_skeletal_base.stl](stl/op1_skeletal_base.stl) | 3.83 cm³ | 4.75 g | 4.02 g |
| **PAW3395 Lens Holder (R1 Pro)** | [paw3395_lens_holder.step](step/paw3395_lens_holder.step) | [paw3395_lens_holder.stl](stl/paw3395_lens_holder.stl) | 1.12 cm³ | 1.39 g | 1.18 g |
| **Skeletal Base (R1 SE)** | [op1_skeletal_base_r1se.step](step/op1_skeletal_base_r1se.step) | [op1_skeletal_base_r1se.stl](stl/op1_skeletal_base_r1se.stl) | 3.83 cm³ | 4.74 g | 4.02 g |
| **PAW3395SE Lens Holder (R1 SE)** | [paw3395se_lens_holder.step](step/paw3395se_lens_holder.step) | [paw3395se_lens_holder.stl](stl/paw3395se_lens_holder.stl) | 1.27 cm³ | 1.57 g | 1.33 g |
| **Total R1 Pro Kit (Ultralight)** | — | [assembly_preview_with_pcb.glb](stl/assembly_preview_with_pcb.glb) | **14.82 cm³** | **18.37 g** | **15.56 g** |
| **Total R1 Pro Kit (Side Buttons)** | — | [assembly_preview_sidebuttons.glb](stl/assembly_preview_sidebuttons.glb) | **15.42 cm³** | **19.12 g** | **16.19 g** |
| **Total R1 SE Kit (Ultralight)** | — | — | **14.96 cm³** | **18.55 g** | **15.70 g** |
| **Total R1 SE Kit (Side Buttons)** | — | [assembly_preview_r1se_sidebuttons.glb](stl/assembly_preview_r1se_sidebuttons.glb) | **15.56 cm³** | **19.30 g** | **16.34 g** |

---

## Side-Button Thumb-Paddle Variant (`op1_hex_shell_sidebuttons`)

![Side-button shell variant showing OP1-arched 3D-pillowed +X MB4/MB5 thumb paddles, horizontal hinge slices, and Z=23.50 mm upper PCB bosses](renders/sidebuttons_variant_check.png)

- **Upper Side-Button PCB Mounts:** Two heavy-duty ceiling screw bosses (`OD = 5.50 mm`, `ID = 1.84 mm` M2 pilot holes with `1.20 mm` PA12 powder-drain vents) at **`(-1.060, -10.600)`** (front, anchored with a `3.6 × 6.2 mm` roof spine + `7.4 × 2.8 mm` transverse cross-rib) and **`(+19.640, +18.490)`** (rear, braced into the right shoulder wall via a `5.2 × 3.8 × 5.6 mm` block below the hex grid) with flat mounting seats at **`Z = 23.500 mm`**.
- **Reinforced Shell-to-Base Bosses:** All 4 corner shell bosses keep `OD = 4.70 mm` locating pegs (`Z = 2.00..3.55 mm`) for the base collars while stepping up to **`OD = 5.90 mm`** (front) and **`OD = 6.20 mm`** (rear) above `Z = 3.55 mm` with two-tier side-wall anchor gussets (`5.6 / 7.2 mm` wide bases).
- **OP1-Arched, Ergonomic MB4/MB5 Thumb Paddles (`+X` Thumb Wall):**
  - Contoured smoothly along OP1 8k's parabolic side-button curve (`z_arch(y) = 23.15 - 0.0068 × (y - 4.0)²` derived from `OP1_Shell_NEW.stp`) with **3D-pillowed elliptical dome caps** (`+1.05 mm` crest) matched to the curved `+X` shell wall.
  - **MB5 (Front):** Living hinge at `Y = -21.20 mm`, inward plunger pad at `(+24.300, -16.000, +20.500) mm` (`Y = [-17.90..-14.10], Z = [19.10..21.90]`).
  - **MB4 (Rear):** Living hinge at `Y = +7.70 mm` (`~3.8 mm` flex neck matching MB5), L-stepped internal plunger connecting cleanly from the raised arch paddle down to `(+24.300, +0.900, +20.700) mm` (`Y = [-2.10..+3.90], Z = [19.10..22.30]`).
  - Framed by curved `0.90 mm` top/bottom U-slots following `z_arch(y) ± 2.65 mm` (`R = 0.45 mm` rounded hinge roots) and a `1.20 mm` divider gap perpendicular to the arch at `Y = -8.00 mm`.
  - Shares the exact `op1_skeletal_base`, `paw3395_lens_holder`, and `Z = 14.150 mm` LMB/RMB click geometry (`+0.75 g` PLA+ / `+0.64 g` PA12 vs. the ultralight shell).

---

## VXE R1 SE Bottom Hardware (`op1_skeletal_base_r1se` & `paw3395se_lens_holder`)

![VXE R1 SE skeletal base, PAW3395SE lens holder, 12-solid R1 SE PCB fitment, and cross-sections](renders/r1se_fitment_check.png)

- **Dedicated 10-Dot Skate Landing Zones (`Z = 0.00 mm`):** Both bases feature flat front and rear crescents plus dual sensor-area pads supporting **4 front dots + 4 rear dots + 2 sensor dots** (`6.0–6.5 mm`) with `100%` pad coverage and `0.0000 mm³` overlap against the 4 recessed bottom screw counterbores (`D = 4.60 mm`).
- **Real-World R1 Pro Lens Fitment Update (`paw3395_lens_holder`):** Redesigned as a sealed-floor open-front U-cradle (`22.80 × 24.20 mm` outer core fitting `23.6 × 27.0 mm` base windows, widened `20.40 mm` open-front pocket at `Z = 2.150 mm`, solid bottom floor with `weight_cuts` removed to block stray light/dust, and `10.4 × 16.0 mm` optical aperture at `(0.000, +4.200)`), eliminating front-wall interference against the real physical PAW3395 lens (`Y ≈ -6.8..+13.8 mm`).

---

## Internal Hardware Fitment & Cross-Sections

![Ghosted OP1 shell showing VXE R1 Pro PCB, switches, rotary encoder, scroll wheel, and PAW3395 lens fitment](renders/internal_pcb_fitment.png)

![True 2D CAD cross-section verification at X=0 centerline, X=+16.85 LMB plunger/switch, and Y=+12.11 rear clamping stack](renders/cross_sections_check.png)

### Key Design & Fitment Highlights
- **True VXE R1 Pro Mounting:** Uses the exact VXE R1 Pro PCB hole layout from `vxe-r1-pro-pcb.step` (`(+8.43, -17.17)` front boss on the skeletal base; `(+15.27, +12.11)` and `(-15.73, +12.11)` rear standoffs integrated into `paw3395_lens_holder`, all flat at `Z = 6.200 mm`).
- **Zero-Collision Alignment (`DY_PCB = +2.50 mm`, `DZ_PCB = +6.20 mm`, `DZ_OP1 = +0.80 mm`):** Unscaled OP1 8k outer shape (`37.27 mm` height) with `1.054 mm` B-Rep clearance over the Rotary Encoder, `0.562 mm` clearance on the `-X` PCB side wing, a lengthened `X = [-4.15, +4.15], Y = [-46.0, -18.0]` scroll slot compatible with both the stock 22 mm wheel and `scroll-20mm.obj`, and an unobstructed front USB-C arch tunnel.
- **Tuned 0.4 mm FDM & MJF PA12 Engineering & Positive Alignment:** `0.85 mm` living-hinge straps (MJF PA12 tuned) recessed under the outer trigger split seam, widened `1.10 mm` LMB–RMB nose gap and `1.06 mm` outer trigger-to-sidewall clearance preventing rub, `1.84 mm` M2 pilot holes with `1.20 mm` PA12 powder-drain vents tuned for MJF PA12 screw bite, `14.150 mm` click plungers (`0.15 mm` pre-travel over the `14.000 mm` switch tops), dual under-switch PCB support rails with central solder-pin clearance channels, reinforced `7.40 mm` rear lens-holder clamping bridges (`0.82–1.05 mm` wall around `D = 5.30 mm` guide holes), integrated **`-X` scroll-wheel axle guide U-fork** (`X = [-5.90..-4.70]`, `Y = -30.25`, `3.50 mm` slot capturing the `D = 3.00 mm` axle up to `Z = 18.800 mm` with `Z = 12.20 mm` MMB clearance), **4 self-centering locating collars** (`ID = 5.14 mm`, `0.88 mm` MJF-safe wall, `Z = 3.30 mm`, `0.22 mm` radial slip fit) + perimeter `inner_lip` (`Z = 2.28 mm`, `0.40 mm` radial clearance above `BASE_RIM_TOP_Z = 1.00 mm`, `0.20 mm` seam gap) for snap-in shell alignment, 4 corner dot-skate pads (`Z = 0.000 mm`), 4 bottom screw counterbores (`D = 4.60 mm`) outside the skates, and rotated stock `FPZ 502540` battery (`44 × 25 × 5 mm` incl. Kapton BMS) fitment at `X = [-22.0, +22.0], Y = [10.5, 35.5], Z = [14.0, 19.0]` with the Kapton/wire end facing `+X` toward `Battery_Conn` (or small 150–250 mAh LiPo on the rear base frame `Y = [26.0, 40.5]`).
- **Verification Results ([verify_and_render.py](cad/verify_and_render.py)):**
  - All 6 `.step` files valid (`1 solid` each); all 6 `.stl` files `watertight=True` and `is_winding_consistent=True`.
  - Pairwise `manifold3d` boolean intersections across all 4 kit combinations (R1 Pro & R1 SE × Ultralight & Side-Button shells vs. respective bases & lens holders) = **`0.0000 mm³`**.
  - Boolean intersections across all kit parts against all 12 solids of `vxe-r1-pro-pcb.step`, all 12 solids of `vxe-r1-se-pcb.step`, `scroll-20mm.obj`, the rotated `44 × 25 × 5 mm` `502540` battery box (`+0.5 mm` margin + wire exit zone), and the T-shaped `DM119-KEY` + `CON2` daughterboard model (`CON2` to `Side_Conn` span `28.7 mm` straight / `45.7 mm` Manhattan) = **`0.0000 mm³`**.
  - Critical dimensions verified in spec: LMB/RMB plungers `Z = 14.150 mm`, upper PCB boss seats `Z = 23.500 mm`, MB4/MB5 inward plunger tips `X = 24.300 mm`, main PCB bosses `Z = 6.200 mm` (`Y = +12.11` Pro / `Y = +14.11` SE), optical windows & USB-C corridor = **`0.0000 mm³`** obstruction.

Print settings and the 7-screw (ultralight) / 9-screw (side-button) assembly guide are documented in [README.md](README.md).
