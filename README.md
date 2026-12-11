# VXE R1 Pro / R1 SE → Endgame Gear OP1 8k Ultralight Hex Mod (Modular Kit)

A custom, lightweight 3D-printable shell, open-truss skeletal base, and separate bottom-clamping lens holder to convert a **VXE R1 Pro** or **VXE R1 SE** PCB into an **Endgame Gear OP1 8k** shape (`118.6 × 60.5 × 37.3 mm`, rounded-hexagon weight reduction). Both PCBs share **two interchangeable upper shells** paired with the matching PCB base + lens holder:
- **`op1_hex_shell`** — Ultralight minimal shell (side buttons deleted).
- **`op1_hex_shell_sidebuttons`** — Side-button shell with VXE R1 upper daughterboard mounts (`Z = 23.50 mm`) and integrated opposing-hinge, **OP1-arched 3D-pillowed MB4/MB5 thumb paddles**.

> **PCB Compatibility Note:** **R1 Pro** and **R1 SE** share the same front-left boss (`+8.43, -17.17`) and upper shell, **but** differ at the rear PCB screws (`Y = +12.11` Pro vs. `+14.11` SE) and optical lens geometry (`Z = 2.20` Pro vs. `3.20` SE) — choose the matching base + lens holder below. Neither base fits VXE R1S (whose front screw sits ~2.2 mm further forward).

---

## 1. Files & Verified Specs

All geometries are exported as single-solid valid **B-Rep STEP** files (ideal for Fusion 360 or OrcaSlicer/Bambu Studio STEP import) and **watertight binary STLs** in assembled coordinates (`Z = 0.00 mm` = skate contact plane):

| Part | STEP File | STL File | Volume | PLA+ (1.24 g/cm³) | ABS / PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **OP1 Hex Shell (Ultralight — MJF `0.85 mm`)** | `step/op1_hex_shell.step` | `stl/op1_hex_shell.stl` | 9.86 cm³ | 12.23 g | 10.35 g |
| **OP1 Hex Shell (Side Buttons — MJF `0.85 mm`)** | `step/op1_hex_shell_sidebuttons.step` | `stl/op1_hex_shell_sidebuttons.stl` | 10.47 cm³ | 12.98 g | 10.99 g |
| **OP1 Hex Shell (Ultralight — FDM `1.02 mm`)** | `step/op1_hex_shell_fdm.step` | `stl/op1_hex_shell_fdm.stl` | 9.88 cm³ | 12.25 g | 10.37 g |
| **OP1 Hex Shell (Side Buttons — FDM `1.02 mm`)** | `step/op1_hex_shell_sidebuttons_fdm.step` | `stl/op1_hex_shell_sidebuttons_fdm.stl` | 10.49 cm³ | 13.00 g | 11.01 g |
| **Skeletal Base (R1 Pro)** | `step/op1_skeletal_base.step` | `stl/op1_skeletal_base.stl` | 3.83 cm³ | 4.75 g | 4.02 g |
| **PAW3395 Lens Holder (R1 Pro)** | `step/paw3395_lens_holder.step` | `stl/paw3395_lens_holder.stl` | 1.12 cm³ | 1.39 g | 1.18 g |
| **Skeletal Base (R1 SE)** | `step/op1_skeletal_base_r1se.step` | `stl/op1_skeletal_base_r1se.stl` | 3.83 cm³ | 4.74 g | 4.02 g |
| **PAW3395SE Lens Holder (R1 SE)** | `step/paw3395se_lens_holder.step` | `stl/paw3395se_lens_holder.stl` | 1.27 cm³ | 1.57 g | 1.33 g |
| **Total R1 Pro Kit (Ultralight)** | — | — | **14.82 cm³** | **18.37 g** | **15.56 g** |
| **Total R1 Pro Kit (Side Buttons)** | — | — | **15.42 cm³** | **19.12 g** | **16.19 g** |
| **Total R1 SE Kit (Ultralight)** | — | — | **14.96 cm³** | **18.55 g** | **15.70 g** |
| **Total R1 SE Kit (Side Buttons)** | — | — | **15.56 cm³** | **19.30 g** | **16.34 g** |

- **3D Assembly Previews:** `stl/assembly_preview_with_pcb.glb` (R1 Pro ultralight), `stl/assembly_preview_sidebuttons.glb` (R1 Pro side buttons), and `stl/assembly_preview_r1se_sidebuttons.glb` (R1 SE side buttons)
- **Battery & Estimated Complete Mouse Weight:**
  - **Stock R1 Pro Max `FPZ 502540` (500 mAh, `44 × 25 × 5 mm` incl. Kapton BMS, ~9.5 g):** **~38–42 g** complete (mounts **rotated sideways**—44 mm length along `X`, 25 mm width along `Y`—centered at `X = -22.0..+22.0 mm`, `Y = +10.5..+35.5 mm`, `Z = 14.0..19.0 mm` with the yellow Kapton/wire end facing `+X` toward `Battery_Conn` and held with a strip of kapton/foam tape; verified `0.000 mm³` collision with 0.5 mm margin + wire exit zone on both R1 Pro and R1 SE, plus `0.000 mm³` against the T-shaped `DM119-KEY` daughterboard model).
  - **Optional Ultralight 150–250 mAh LiPo (~3–4 g):** **~31–35 g** complete (mounts on the rear base frame `Y = +26..+40.5 mm`).
- **Scroll Wheel Compatibility:** Verified with `0.000 mm³` interference for both the stock 22 mm VXE scroll wheel (`vxe-r1-pro-pcb.step`) and the `20 mm` ultralight scroll wheel (`scroll-20mm.obj`).

---

## 2. Recommended MJF PA12 & 0.4 mm FDM Print Settings

- **MJF PA12 (Recommended):** Order in **HP Jet Fusion PA12 (bead-blasted, dyed black)**. No supports are needed; all minimum walls (`>= 0.79–0.85 mm`), living hinges (`0.85 mm`), and gaps (`>= 0.90 mm`) are tuned for isotropic PA12. Before threading screws, blow compressed air through every `D = 1.84 mm` M2 pilot hole and its `D = 1.20 mm` powder-drain vent so trapped unsintered powder cannot pack under the screw tip.

| Parameter | `op1_hex_shell` / `_sidebuttons` (`_fdm` for FDM) | `op1_skeletal_base` / `_r1se` | `paw3395_lens_holder` / `paw3395se_` |
| :--- | :--- | :--- | :--- |
| **Shell File Choice** | **MJF PA12:** standard files (`0.85 mm` hinge). **FDM:** use **`*_fdm`** (`1.02 mm` layer-fatigue-safe hinge) | Shared for both MJF and FDM | Shared for both MJF and FDM |
| **Material** | **MJF PA12** (best, dyed black) / **PETG** (FDM) / tough PLA+ (e.g. eSun PLA+) / ABS-ASA (enclosed printer) — *avoid matte/silk PLA, PA-CF/PETG-CF, standard SLA resin, TPU for the living hinges* | **MJF PA12** / PLA+ / PETG / PA-CF | **MJF PA12** (dyed black) / **Black opaque** PETG / PLA+ — required to block LED stray light |
| **Nozzle / Layer Height (FDM)** | 0.4 mm / **0.12–0.16 mm** | 0.4 mm / **0.16–0.20 mm** | 0.4 mm / **0.12–0.16 mm** |
| **Wall Loops / Infill (FDM)** | **3 walls**, 100% infill | **3 walls**, 100% infill | **3 walls**, 100% infill |
| **Orientation (FDM)** | **Rear tail down (~40–45° tilt)** or upright (`Z`-up) with **Tree Supports on build plate only**; orient living hinges parallel to print layers where possible for fatigue durability (block supports inside LMB/RMB trigger gaps and MB4/MB5 thumb U-slots) | **Flat on `Z = 0` bottom face** | **Flat on `Z = 0.25` bottom face** |
| **Supports Needed?** | MJF: **No** / FDM: **Yes** (Tree / Organic on build plate only) | **No** (short 10.6 mm flat bridges under rear clamping bars print cleanly) | **No** |

**Post-print quick check:**
- Flex each LMB/RMB trigger (and each MB4/MB5 thumb paddle on `op1_hex_shell_sidebuttons`) gently 2–3 times by ~1 mm to seat the `0.85 mm` living hinges — do not hyperextend LMB/RMB upward before installing the PCB.
- Clean any stringing or unfused powder inside the `D = 1.84 mm` M2 self-tapping pilot holes (and `D = 1.20 mm` PA12 powder-drain vents) and test-thread the stock screws before installing the PCBs (including the `(-1.06, -10.60)` and `(+19.64, +18.49)` ceiling bosses on the side-button shell).

---

## 3. Hardware & Bill of Materials

- **7× Stock VXE R1 Pro M2 screws** (ultralight) or **9× screws** (side-button variant), reused from donor mouse:
  - **3×** Main PCB mounting screws (1 front-left, 2 rear)
  - **4×** Base-to-shell screws (recessed counterbores accessible from bottom without peeling skates)
  - **2×** Upper side-button daughterboard screws *(side-button variant only)*
- **4–10× Universal PTFE Dot Skates** (`6.0–6.5 mm` recommended, `0.6–0.8 mm` thick) — flat `Z = 0.00 mm` crescent landing zones accommodate **4 front dots** (`(±7.0, -48.2)` & `(±17.5, -38.5)`), **4 rear dots** (`(±6.8, +47.8)` & `(±15.5, +44.0)`), plus **2 optional sensor dots** (front & rear of the sensor window at `(0.0, -13.0/+23.0)` Pro or `(0.0, -13.3/+23.8)` SE), all clear of the 4 bottom screw counterbores.
- **VXE R1 Pro internals:** Main PCB, PAW3395 optical lens (`Body59`), scroll wheel (stock 22 mm or `scroll-20mm`), battery, plus the **VXE R1 upper side-button PCB & ribbon/JST cable** *(side-button variant only)*.

---

## 4. Step-by-Step Assembly

1. **Seat the PAW3395 Lens:** Drop the stock transparent PAW3395 optical lens into the rectangular pocket of `paw3395_lens_holder` (making sure the optical prism sits squarely over the central aperture).
2. **Pre-fit Base + Lens Holder:** Insert `paw3395_lens_holder` **up from underneath** through the central window of `op1_skeletal_base` so its two rear standoffs slide up through the `D = 5.30 mm` guide collars and its lateral clamping wings rest under the base clamping bridges.
3. **Mount the VXE R1 PCB:** Lower the PCB onto the three `Z = 6.20 mm` standoffs (1 front-left standoff on the skeletal base + 2 rear standoffs on the lens holder), guiding the `-X` scroll-wheel axle down into the base's `3.50 mm` vertical U-fork slot (`X = -5.90..-4.70`) and verifying the switch edges rest cleanly on the dual under-switch support rails.
4. **Lock the PCB Sandwich:** Thread the **3 stock PCB screws** from the top of the PCB into the front-left boss and two rear lens-holder standoffs. Tightening the 2 rear screws clamps the PCB, PAW3395 lens, lens holder, and skeletal base into a single rigid sandwich.
5. **Mount the Battery:**
   - **Stock `FPZ 502540` (500 mAh, `44 × 25 × 5 mm` incl. Kapton BMS):** Place it **rotated sideways** (44 mm along `X`, 25 mm along `Y`) at `X = -22.0..+22.0 mm`, `Y = +10.5..+35.5 mm`, `Z = 14.0..19.0 mm` with the yellow Kapton/wire end facing `+X` (toward `Battery_Conn`), secure it with a strip of kapton or foam tape across to the shell/rear base frame, and route wires flat clear of the top hex holes.
   - **Small LiPo (150–250 mAh):** Secure onto the rear slotted battery frame (`Y = +26..+40.5 mm`) using double-sided tape or a thin zip-tie/kapton strap through the side slots.
6. **Install the Upper Side-Button PCB *(Side-Button Variant Only)*:** Seat the VXE R1 `DM119-KEY` daughterboard underneath the two `Z = 23.50 mm` ceiling bosses inside `op1_hex_shell_sidebuttons` with the right-angle switches facing `+X`, secure with the **2 stock upper PCB screws**, verify crisp contact against the `X = 24.30 mm` MB4/MB5 inward plungers, and connect its FPC/JST cable from `CON2` (`(+8.86, -3.21, 21.5)`) to the main PCB `Side_Conn` header (`X = [-19.70, -11.10], Y_pcb = [2.37, 4.37]`; cable span `28.7 mm` straight-line / `45.7 mm` Manhattan).
7. **Close the OP1 Hex Shell:** Lower the shell straight down over the front USB-C port and scroll wheel so the 4 shell screw bosses drop into the skeletal base's **4 self-centering locating collars** (`ID = 5.14 mm`, `0.88 mm` wall, `Z = 3.30 mm`) and the rim seats onto the `0.40 mm`-inset locating lip (`0.20 mm` seam clearance above `BASE_RIM_TOP_Z = 1.00 mm`).
8. **Fasten & Apply Skates:** Install the **4 shell screws** into the counterbored holes on the bottom of `op1_skeletal_base`, verify crisp LMB/RMB clicks (`0.15 mm` nominal pre-travel — sand the plunger pad slightly to increase travel, or add a thin strip of aluminum/kapton tape as a shim to tighten) and MB4/MB5 actuation, then stick your **4+4 front/rear (plus optional 2 sensor) PTFE dot skates** onto the flat crescent/sensor landing zones.

---

## 5. LOD Verification

Before finalizing your skates, measure the distance from the mousepad surface to the underside of the main PCB on your **stock VXE R1 Pro / Pro Max** (with stock skates installed) and compare it with this kit's `DZ_PCB = 6.20 mm` plus your dot-skate thickness (`0.6–0.8 mm` → `~6.8–7.0 mm` total). If LOD feels too high or tracking drops out, adjust skate thickness or `DZ_PCB` in `cad/build_mod.py`.

---

## 6. Regenerating or Customizing (`cad/`)

The design is fully parametric and open-source. Place the source CAD files (VXE R1 Pro PCB STEP, R1 SE PCB STEP, OP1 8k STEP, and `scroll-20mm.obj`) in a folder and set the `VXE_SRC_DIR` environment variable to that path before running the scripts:
- `cad/inspect_brep.py` — Inspects source STEP geometry and wall profiles.
- `cad/build_mod.py` — Parametric `build123d` / OpenCascade + `shapely` generator (`DZ_OP1`, `DY_PCB`, `DZ_PCB`, hex pitch/size, screw/skate coords).
- `cad/verify_and_render.py` — Automated watertightness, `manifold3d` 0.000 mm³ interference suite across all 12 PCB components, rotated `44 × 25 × 5 mm` `502540` battery box (incl. wire exit), and T-shaped `DM119-KEY` + `CON2` daughterboard model (from FCC photos), dimensional checks, and PNG renders (`renders/`).
