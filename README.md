# VXE R1 Pro → Endgame Gear OP1 8k Ultralight Hex Mod (3-Part Kit + Side-Button Variant)

A custom, lightweight 3D-printable shell, open-truss skeletal base, and separate bottom-clamping PAW3395 lens holder to convert a **VXE R1 Pro** PCB into an **Endgame Gear OP1 8k** shape (`118.6 × 60.5 × 37.3 mm`, rounded-hexagon weight reduction). Available with **two interchangeable upper shell options** sharing the same base and lens holder:
- **`op1_hex_shell`** — Ultralight minimal shell (side buttons deleted).
- **`op1_hex_shell_sidebuttons`** — Side-button shell with VXE R1 upper daughterboard mounts (`Z = 23.50 mm`) and integrated opposing-hinge, **OP1-arched 3D-pillowed MB4/MB5 thumb paddles**.

> **Note on R1 Pro vs. R1S:** The front PCB screw boss in this kit uses the exact **VXE R1 Pro** PCB coordinates (`+8.43, -17.17` in assembly frame) verified against `vxe-r1-pro-pcb.step` and is **not** interchangeable with VXE R1S mods (whose front screw sits ~2.2 mm further forward).

---

## 1. Files & Verified Specs

All geometries are exported as single-solid valid **B-Rep STEP** files (ideal for Fusion 360 or OrcaSlicer/Bambu Studio STEP import) and **watertight binary STLs** in assembled coordinates (`Z = 0.00 mm` = skate contact plane):

| Part | STEP File | STL File | Volume | PLA+ (1.24 g/cm³) | ABS / PA12 (1.05 g/cm³) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **OP1 Hex Shell (Ultralight)** | `step/op1_hex_shell.step` | `stl/op1_hex_shell.stl` | 9.32 cm³ | 11.56 g | 9.79 g |
| **OP1 Hex Shell (Side Buttons)** | `step/op1_hex_shell_sidebuttons.step` | `stl/op1_hex_shell_sidebuttons.stl` | 9.69 cm³ | 12.01 g | 10.17 g |
| **Skeletal Base** | `step/op1_skeletal_base.step` | `stl/op1_skeletal_base.stl` | 3.04 cm³ | 3.77 g | 3.19 g |
| **PAW3395 Lens Holder** | `step/paw3395_lens_holder.step` | `stl/paw3395_lens_holder.stl` | 1.11 cm³ | 1.38 g | 1.17 g |
| **Total Kit (Ultralight)** | — | — | **13.48 cm³** | **16.71 g** | **14.15 g** |
| **Total Kit (Side Buttons)** | — | — | **13.84 cm³** | **17.17 g** | **14.54 g** |

- **3D Assembly Previews:** `stl/assembly_preview_with_pcb.glb` (ultralight) and `stl/assembly_preview_sidebuttons.glb` (side-button variant)
- **Estimated Complete Mouse Weight** (with stock VXE R1 Pro PCB + switches + scroll + 150–250 mAh LiPo + dot skates): **~31–35 g**.
- **Scroll Wheel Compatibility:** Verified with `0.000 mm³` interference for both the stock 22 mm VXE scroll wheel (`vxe-r1-pro-pcb.step`) and the `20 mm` ultralight scroll wheel (`scroll-20mm.obj`).

---

## 2. Recommended 0.4 mm FDM Print Settings

| Parameter | `op1_hex_shell` / `op1_hex_shell_sidebuttons` | `op1_skeletal_base` | `paw3395_lens_holder` |
| :--- | :--- | :--- | :--- |
| **Material** | PLA+ / PETG / ABS / PA-CF *(avoid brittle matte PLA for living hinges)* | PLA+ / ABS / PA-CF | PLA+ / PETG / ABS (dark/opaque preferred to block stray LED light) |
| **Nozzle / Layer Height** | 0.4 mm / **0.12–0.16 mm** | 0.4 mm / **0.16–0.20 mm** | 0.4 mm / **0.12–0.16 mm** |
| **Wall Loops / Infill** | **3 walls**, 100% infill | **3 walls**, 100% infill | **3 walls**, 100% infill |
| **Orientation** | **Rear tail down (~40–45° tilt)** or upright (`Z`-up) with **Tree Supports on build plate only** (block supports inside the LMB/RMB trigger split gap and the OP1-arched, rounded-end `0.60 mm` MB4/MB5 thumb U-slots) | **Flat on `Z = 0` bottom face** | **Flat on `Z = 0.25` bottom face** |
| **Supports Needed?** | Yes (Tree / Organic on build plate only) | **No** (short 10.6 mm flat bridges under rear clamping bars print cleanly) | **No** |

**Post-print quick check:**
- Flex each LMB/RMB trigger (and each MB4/MB5 thumb paddle on `op1_hex_shell_sidebuttons`) gently 2–3 times by 1 mm to seat the living hinges.
- Clean any stringing inside the `D = 1.88 mm` M2 self-tapping pilot holes and test-thread the stock screws before installing the PCBs (including the `(-1.06, -10.60)` and `(+19.64, +18.49)` ceiling bosses on the side-button shell).

---

## 3. Hardware & Bill of Materials

- **7× Stock VXE R1 Pro M2 screws** (ultralight) or **9× screws** (side-button variant), reused from donor mouse:
  - **3×** Main PCB mounting screws (1 front-left, 2 rear)
  - **4×** Base-to-shell screws (recessed counterbores accessible from bottom without peeling skates)
  - **2×** Upper side-button daughterboard screws *(side-button variant only)*
- **4× Universal PTFE Dot Skates** (up to **8.5 mm** diameter, placed on the 4 wide corner pads at `X = ±16.5, Y = -40.0` and `X = ±15.5, Y = +44.0`).
- **VXE R1 Pro internals:** Main PCB, PAW3395 optical lens (`Body59`), scroll wheel (stock 22 mm or `scroll-20mm`), battery, plus the **VXE R1 upper side-button PCB & ribbon/JST cable** *(side-button variant only)*.

---

## 4. Step-by-Step Assembly

1. **Seat the PAW3395 Lens:** Drop the stock transparent PAW3395 optical lens into the rectangular pocket of `paw3395_lens_holder` (making sure the optical prism sits squarely over the central aperture).
2. **Pre-fit Base + Lens Holder:** Insert `paw3395_lens_holder` **up from underneath** through the central window of `op1_skeletal_base` so its two rear standoffs slide up through the `D = 5.30 mm` guide collars and its lateral clamping wings rest under the base clamping bridges.
3. **Mount the VXE R1 Pro PCB:** Lower the PCB onto the three `Z = 6.20 mm` standoffs (1 front-left standoff on the skeletal base + 2 rear standoffs on the lens holder), verifying the switch edges rest cleanly on the dual under-switch support rails.
4. **Lock the PCB Sandwich:** Thread the **3 stock PCB screws** from the top of the PCB into the front-left boss and two rear lens-holder standoffs. Tightening the 2 rear screws clamps the PCB, PAW3395 lens, lens holder, and skeletal base into a single rigid sandwich.
5. **Mount the Battery:** Secure the LiPo battery onto the rear slotted battery frame (`Y = +22..+40 mm`) using double-sided tape or a thin zip-tie/kapton strap through the side slots, then plug in the battery JST connector (routing wires flat clear of the top hump hex holes).
6. **Install the Upper Side-Button PCB *(Side-Button Variant Only)*:** Seat the VXE R1 upper daughterboard underneath the two `Z = 23.50 mm` ceiling bosses inside `op1_hex_shell_sidebuttons` with the right-angle switches facing `+X`, secure with the **2 stock upper PCB screws**, verify crisp contact against the `X = 24.30 mm` MB4/MB5 inward plungers, and connect its cable to the main PCB `Side_Conn` header (`X = [-19.70, -11.10], Y_pcb = [2.37, 4.37]`).
7. **Close the OP1 Hex Shell:** Lower the shell straight down over the front USB-C port and scroll wheel so its bottom rim seats onto the skeletal base's inner locating lip.
8. **Fasten & Apply Skates:** Install the **4 shell screws** into the counterbored holes on the bottom of `op1_skeletal_base`, verify crisp LMB/RMB clicks (`0.08 mm` pre-travel) and MB4/MB5 actuation, and stick **4 PTFE dot skates** onto the four corner skate pads.

---

## 5. Regenerating or Customizing (`cad/`)

The design is fully parametric and open-source:
- `cad/inspect_brep.py` — Inspects source STEP geometry and wall profiles.
- `cad/build_mod.py` — Parametric `build123d` / OpenCascade + `shapely` generator (`DZ_OP1`, `DY_PCB`, `DZ_PCB`, hex pitch/size, screw/skate coords).
- `cad/verify_and_render.py` — Automated watertightness, `manifold3d` 0.000 mm³ interference suite across all 12 PCB components, dimensional checks, and PNG renders (`renders/`).
