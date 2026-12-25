# CAD & Ready-to-Print STL Files (`cad/stl/`)

All 9 3D-printable components for **ApisSentry v2 (200 mm Optical Tunnel + 31° Flip-Up Ceiling-Sealing Diverter Gate + 70 mm Adafruit `#5138` LED Chimney + Side Electronics Box + Ventilated Catch Box + Speed Track Spools/Sleds)** are pre-exported as **watertight `.STL` files** inside `cad/stl/`.

## Ready-to-Slice STL Files (`cad/stl/`)

| STL File | Dimensions (mm) | Supports? | Description |
| :--- | :---: | :---: | :--- |
| `1_tunnel_body_200mm.stl` | `200 × 78 × 64` | Touching buildplate | Main 200 mm flight tunnel (`44×26` inside), `71.6 mm` ID pocket for 70 mm Adafruit `#5138` LED ring, ceiling seal stop lip, drop-chute T-rails, & solenoid bracket |
| `2_camera_lid_nicla.stl` | `78 × 78 × 8` | None | Pre-flipped chimney cap for Arduino Nicla Vision (`22.86×22.86 mm`) |
| `3_led_diffuser_ring.stl` | `71 × 71 × 1.0` | None | Thin white PLA light-diffusing disc below the 70 mm LED ring |
| `4_flip_up_diverter_gate.stl` | `51 × 37 × 14` | None | Rear-hinged `31.3°` Flip-Up Diverter Gate with downward solenoid pull horn & 1.6 mm fishing-line V-notch |
| `5_one_way_v_funnel.stl` | `60 × 48 × 16` | None | Snap-in one-way V-funnel baffle with top resting flange that seats on the Catch Box's inner ledge |
| `6_side_electronics_box.stl` | `102 × 60 × 29` | None | Side enclosure fitting `18650` holder, `TP4056`, `MT3608`, & `IRF520` |
| `7_side_electronics_lid.stl` | `102 × 60 × 2.4` | None | 4-ear cover lid for the Side Electronics Box |
| `6b_side_electronics_box_solderfree.stl` | `140 × 74 × 36` | None | Enlarged Solder-Free Side Box (`FORIOT 18650 Shield V3` + `2× WAGO 221-415` + `IRF520`) with chimney relief & hive-flange clearance |
| `7b_side_electronics_lid_solderfree.stl` | `140 × 74 × 2.4` | None | 4-ear cover lid for the enlarged Solder-Free Side Box |
| `8_ventilated_catch_box.stl` | `64 × 59 × 59` | None | Slide-on under-porch catch box (`2.0 mm` air slits, inner V-funnel shelf, clears rear solenoid bracket) |
| `9_test_spools_and_sleds.stl` | `118 × 96 × 16` | None | `32 mm` & `64 mm` TT-motor speed spools + 4 notched blind-trial sleds |

![ApisSentry 3D Printable STL Parts](../docs/images/apissentry-3d-print-parts.png)

## Engineering Dimensional Blueprint & Full Spec Sheet
- Full millimeter specifications: [`../docs/dimensional-specifications.md`](../docs/dimensional-specifications.md)
- Multi-view engineering blueprint: [`../docs/images/apissentry-dimensional-blueprint.png`](../docs/images/apissentry-dimensional-blueprint.png)

![ApisSentry Dimensional Blueprint](../docs/images/apissentry-dimensional-blueprint.png)

## Parametric Source Files
- `apissentry_tunnel_v2.scad` — OpenSCAD source for parts 1–8.
- `calibration_spools_and_sleds.scad` — OpenSCAD source for part 9.
- `build_stl_files.py` — Python `manifold3d` + `trimesh` generator verifying 100% watertight STL geometry.
