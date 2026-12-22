# ApisSentry v2 — Complete Engineering & Dimensional Specification Sheet

**Project:** ApisSentry (SIMSEF `JR-ROBO-094`) — **Parth Rakshit** (Grade 7, Cope Middle School)  
**Units:** All linear dimensions in **millimeters (`mm`)**, angles in **degrees (`°`)**, FDM print fit clearance **`+0.15 mm` to `+0.80 mm`**.  
**Engineering Blueprint Image:** `docs/images/apissentry-dimensional-blueprint.png`

![ApisSentry Engineering Dimensional Blueprint](images/apissentry-dimensional-blueprint.png)

---

## 1. Master Assembly Envelope & Key Functional Coordinates

| Engineering Parameter | Exact Value | Engineering Purpose |
| :--- | :---: | :--- |
| **Total Flight Tunnel Length (`X`)** | `200.0 mm` | Fits diagonally or straight on standard `220 × 220 mm` 3D-printer build plates |
| **Tunnel Outer Cross-Section (`W × H`)** | `50.0 × 32.0 mm` | `3.0 mm` rigid white PLA walls block erratic outdoor shadows |
| **Internal Airway Cross-Section (`W × H`)** | `44.0 × 26.0 mm` | Wide enough for honeybees & hornets; narrow enough to stay inside camera FOV |
| **Wall / Floor / Ceiling Thickness** | `3.0 mm` | Structural stiffness with zero warping in white PLA |
| **Camera Optical Center (`X_cam`)** | `44.0 mm` from entrance | Gives full top-down `96 × 96` frame before insect enters reaction runway |
| **Camera Lens Focal Height (`Z_lens`)** | `45.0 mm` above floor | Sharp focus across the entire `44.0 mm` tunnel width |
| **AI Reaction Runway (`X = 44 -> 120 mm`)** | `76.0 mm` (`80 mm` nominal) | At `1.0 m/s` (`1.0 mm/ms`), gives `76 ms` travel budget (`> 50–60 ms` AI + solenoid time) |
| **Diverter Gate Floor Span (`X`)** | `120.0 -> 170.0 mm` (`50.0 mm`) | Covers drop chute when flat (`0°`); blocks full ceiling height when flipped up |
| **Gate Rear Hinge Axle Coordinate (`X, Z`)** | `X = 168.5 mm`, `Z = 2.2 mm` | Rear-hinged so upward swing faces *against* incoming flying predators (`\`) |
| **Gate Closed Ceiling-Seal Angle** | `31.3°` upward | Calculation: `arcsin(26.0 mm airway / 50.0 mm gate)` -> seals against ceiling stop lip at `X = 125.0 mm` |
| **Total Assembled Footprint (`L × W × H`)** | `200.0 × 126.0 × 120.0 mm` | Includes rear `74 mm` hive flange, `29 mm` protruding Side Box, chimney & under-porch catch box |

---

## 2. Part-by-Part Dimensional Specifications (All 9 Printable `.STL` Files)

### Part 1 — `1_tunnel_body_200mm.stl` (Main Optical Flight Tunnel)
- **Overall Bounding Box:** `200.0 × 77.6 × 64.0 mm` (`4,444` triangles, `watertight = True`)
- **Main Rectangular Body:** `200.0 mm (L) × 50.0 mm (W) × 32.0 mm (H)`; internal channel `44.0 mm (W) × 26.0 mm (H)`
- **Optical Chimney (centered at `X = 44.0 mm`, `Y = 0`):**
  - Outer Diameter (`OD`): **`Ø77.6 mm`** (`3.0 mm` wall)
  - Inner Pocket Diameter (`ID`): **`Ø71.6 mm`** (sized for **`Ø70.0 mm` OD Adafruit `#5138` 5V LED Ring** with `+0.8 mm` radial clearance)
  - Inner Diffuser Ledge / Conical Aperture: Steps from **`Ø52.0 mm`** down to **`Ø42.0 mm`** tunnel roof opening
  - Rear Chimney Wire Exit Slot: `28.0 mm (L) × 12.0 mm (H)` notch on right-rear chimney wall
- **Floor Drop-Chute Opening & T-Rails (`X = 120.0..170.0 mm`):**
  - Rectangular Floor Cutout: **`50.0 mm (L) × 38.0 mm (W)`**
  - Front Floor Rest Lip (`X = 120.0..122.2 mm`): `2.2 mm` ledge holding gate flush at `0°`
  - Ceiling Seal Stop Lip (`X = 125.0..128.0 mm`): `3.0 mm (L) × 44.0 mm (W) × 2.2 mm (H)` roof stop bar
  - Under-Floor Chute Collar: `56.0 mm (L) × 44.0 mm (W) × 16.0 mm (drop)` with **`49.0 mm` wide × `2.6 mm` thick** bottom T-rails
- **Rear Hinge & Under-Floor Solenoid Bracket:**
  - Hinge Pin Bore (`X = 168.5 mm`): **`Ø2.3 mm`** through both walls (clearance fit for `Ø2.0 mm × 56 mm` stainless steel rod)
  - Pull-Horn Clearance Slot: `10.0 × 9.0 mm` behind floor opening
  - Solenoid Mounting Shelf (`X = 172.5..196.5 mm`): `24.0 × 20.0 × 15.0 mm` block with `2× Ø2.6 mm` screw holes (`12.0 mm` spacing) + `2×` `3.5 × 2.2 mm` zip-tie strap slots
- **Side Box & Beehive Mounting Holes:**
  - Right Tunnel Wall: `2× Ø3.2 mm` M3 bolt holes at `X = 116.0 mm` and `X = 180.0 mm` (`64.0 mm` center-to-center, `Z = 16.0 mm`)
  - Rear Beehive Mounting Flange (`X = 197.0..200.0 mm`): **`74.0 mm (W) × 48.0 mm (H) × 3.0 mm (T)`** with `4× Ø4.2 mm` wood-screw holes (`62.0 mm` horizontal spacing × `29.0 mm` vertical spacing)

---

### Part 2 — `2_camera_lid_nicla.stl` (Arduino Nicla Vision Chimney Cap)
- **Overall Bounding Box:** `Ø77.6 × 7.5 mm` (`2,072` triangles, `watertight = True`)
- **Top Cap Flange:** `Ø77.6 mm OD × 4.5 mm` thick; **Inner Plug Lip:** `Ø71.0 mm OD × 3.0 mm` deep (`0.3 mm` radial slip fit into `Ø71.6 mm` chimney)
- **Arduino Nicla Vision Recess Pocket:** **`23.6 × 23.6 × 2.7 mm`** square pocket (fits `22.86 × 22.86 mm` Nicla Vision PCB)
- **Center Camera Lens Bore:** **`Ø15.0 mm`** through-hole
- **Fastener & Cable Features:** `4× Ø1.9 mm` M2 self-tapping screw holes on **`19.0 × 19.0 mm`** centers + `13.0 mm` wide × `3.3 mm` deep USB-C / jumper wire channel

---

### Part 3 — `3_led_diffuser_ring.stl` (Translucent White PLA Light Diffuser)
- **Overall Bounding Box:** `Ø70.8 × 1.0 mm` (`576` triangles, `watertight = True`)
- **Dimensions:** **`Ø70.8 mm` OD × `Ø40.0 mm` ID × `1.0 mm` thick** (`5` solid 0.20 mm layers of white PLA soften LED hotspots while letting the center camera view straight down unobstructed)

---

### Part 4 — `4_flip_up_diverter_gate.stl` (`31.3°` Ceiling-Sealing Diverter Gate)
- **Overall Bounding Box:** `50.6 × 37.2 × 13.6 mm` (`912` triangles, `watertight = True`)
- **Main Flap Plate:** **`49.6 mm (L) × 37.2 mm (W) × 1.6 mm (T)`** (`0.4 mm` clearance per side inside `38.0 mm` cutout; ultra-low rotational inertia `~2.1 g`)
- **Rear Hinge Barrel:** **`Ø4.2 mm` OD × `37.2 mm` wide** with **`Ø2.3 mm`** center axle bore
- **Downward Solenoid Pull-Lever Horn:** **`4.5 mm (L) × 7.0 mm (W) × 11.5 mm (drop)`** below hinge axis, with **`Ø1.9 mm`** wire-linkage hole positioned **`9.0 mm` below axle center**
  - *Mechanical Advantage:* A **`4.7 mm` solenoid pull stroke** at `r = 9.0 mm` rotates the `50 mm` gate through the full **`31.3°` upward arc** (`26.0 mm` vertical tip travel) in `< 15 ms`!
- **Benchtop Test-Track Tow Slot:** **`1.6 mm` wide × `3.5 mm` deep** center front V-notch so `10 lb` clear fishing line passes freely even when the gate flips up

---

### Part 5 — `5_one_way_v_funnel.stl` (Snap-In One-Way Predator Baffle)
- **Overall Bounding Box:** `54.0 × 42.0 × 16.0 mm` (`32` triangles, `watertight = True`)
- **Top Entrance Rim:** `54.0 × 42.0 mm` outer (`48.4 × 36.4 mm` inner opening)
- **Bottom One-Way Exit Slot:** Tapers down `16.0 mm` at steep angled walls to a **`30.4 × 12.4 mm`** narrow lower slot (hornets and wasps drop straight through, then walk around the outer perimeter below the overhang and cannot fly back up)

---

### Part 6 & Part 7 — `6_side_electronics_box.stl` & `7_side_electronics_lid.stl`
- **Box Bounding Box:** `102.0 mm` (with `2× 5.0 mm` mounting ears; `92.0 mm` body) `× 60.0 mm (H) × 29.0 mm (D)` (`1,904` triangles)
- **Internal Compartment:** **`86.0 mm (L) × 54.0 mm (H) × 26.0 mm (D)`** (`3.0 mm` walls)
  - Fits: `18650` single-cell holder (`77.5 × 21 × 21 mm`), `TP4056` (`28 × 17 mm`), `MT3608` (`37 × 17 mm`), and `IRF520` module (`33 × 25 mm`)
- **Cable & Bolt Ports:**
  - Back Wall: `2× Ø3.2 mm` M3 bolt holes (`64.0 mm` spacing, matching right tunnel wall)
  - Top Wall: `6.5 × 8.0 mm` solar input cable port
  - Front-Left Wall: `10.0 × 12.0 mm` wire pass-through from optical chimney
  - Bottom Wall: `14.0 × 10.0 mm` wire pass-through to `5V` solenoid
- **Cover Lid (`7_side_electronics_lid.stl`):** **`102.0 × 60.0 × 2.4 mm`** flat plate with `4× Ø3.2 mm` corner ear holes aligning with `4× Ø2.7 mm` M3 self-tapping pilot holes on the box (`97.0 × 44.0 mm` screw pattern)

---

### Part 8 — `8_ventilated_catch_box.stl` (Slide-On Under-Porch Predator Catch Box)
- **Overall Bounding Box:** `72.0 × 59.0 × 58.8 mm` (`524` triangles, `watertight = True`)
- **Internal Chamber:** `67.2 mm (L) × 49.2 mm (W) × 53.6 mm (H)` (`2.4 mm` walls)
- **Top T-Rail Slide Grooves:** `49.6 mm` wide × `3.2 mm` tall C-channels that slide smoothly onto the tunnel's `49.0 × 2.6 mm` under-floor T-rails (`0.3 mm` clearance per side) with a rear end-stop
- **Ventilation Slits:** **`2.0 mm` wide × `36.0 mm` tall** vertical air slots spaced every `8.0 mm` on all four walls (keeps airflow fresh while being `2–3×` narrower than any wasp or honeybee thorax)

---

### Part 9 — `9_test_spools_and_sleds.stl` (Benchtop Speed-Calibration Spools & Blind-Trial Sleds)
- **32 mm Speed Spool (`0.2 m/s` @ 3V, `0.5 m/s` @ 6V):**
  - Winding Drum Diameter: **`Ø32.0 mm`** (`100.5 mm` ≈ **`10.0 cm` circumference per revolution**)
  - Outer Flanges: `Ø40.0 mm` (`1.6 mm` thick + `45°` support-free top bevel); Total Height: **`15.8 mm`**
- **64 mm Speed Spool (`1.0 m/s` @ 6V):**
  - Winding Drum Diameter: **`Ø64.0 mm`** (`201.1 mm` ≈ **`20.0 cm` circumference per revolution**)
  - Outer Flanges: `Ø72.0 mm`; Total Height: **`15.8 mm`**
- **TT Gear Motor Double-Flat Bore (Both Spools):** **`Ø5.60 mm` circle × `3.85 mm` flat-to-flat** (`+0.15 mm` press-fit tolerance for standard `5.4 × 3.7 mm` TT motor output shaft) + `Ø2.5 mm` radial M3 set-screw hole + `Ø1.8 mm` line tie-off hole
- **4× Low-Profile Specimen Sleds:**
  - Body: **`10.0 mm (W) × 15.0 mm (L) × 1.0 mm (H)`** in white PLA (`22°` ski-tip front bevel in OpenSCAD)
  - Front Tow Eyelet: **`Ø1.8 mm`** (`2.6 mm` behind nose); Center Thorax Glue Dimple: **`Ø3.2 × 0.3 mm`**
  - Rear Tactile Blind-Trial Notches (`0.8 × 1.1 mm` cutouts): **`1` = Honeybee**, **`2` = Yellowjacket**, **`3` = Paper Wasp**, **`4` = Hornet**

---

## 3. Fitted Off-the-Shelf Hardware Reference Dimensions

| Hardware Component | Real Physical Size (mm) | Matching 3D-Printed Feature & Clearance |
| :--- | :---: | :--- |
| **Arduino Nicla Vision (`ABX00051`)** | `22.86 × 22.86 mm` | `23.6 × 23.6 mm` lid pocket (`+0.74 mm`) + `Ø15.0 mm` lens opening |
| **Adafruit `#5138` 5V LED Ring** | `Ø70.0 mm OD × Ø50.0 mm ID × 1.6 mm` | `Ø71.6 mm ID` chimney pocket (`+1.6 mm`) resting on `Ø70.8 mm` diffuser |
| **5V Mini Push-Pull Solenoid** | `~20.3 × 12.2 × 11.0 mm`, `4.5–10 mm` stroke | `24 × 20 mm` under-floor shelf with `M2/M2.5` holes + universal zip-tie slots |
| **18650 Battery in Single Holder** | `77.5 × 21.0 × 21.0 mm` | `86.0 × 54.0 × 26.0 mm` Side Electronics Box interior (`+8.5 mm` wire room) |
| **TP4056 + MT3608 + IRF520 PCBs** | `28×17`, `37×17`, `33×25 mm` | Mount side-by-side below `18650` holder inside `86 × 54 mm` Side Box |
| **304 Stainless Hinge Rod** | `Ø2.0 mm × 56.0 mm` cut length | `Ø2.3 mm` hinge bores (`+0.30 mm` free-spinning clearance) |
| **TT Gearbox Motor Shaft** | `Ø5.40 mm × 3.70 mm` double-flat | `Ø5.60 mm × 3.85 mm` press-fit spool hub bore |
