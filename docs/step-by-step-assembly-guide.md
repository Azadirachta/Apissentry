# ApisSentry v2 — Step-by-Step Assembly, Wiring & Calibration Guide

Complete build instructions for **ApisSentry v2 (200 mm Optical Tunnel + 31° Flip-Up Ceiling-Sealing Diverter Gate + One-Way V-Funnel + Side Electronics Box)**.

---

## Safety Rules Before Starting
1. **Safety Glasses On:** Wear ANSI Z87.1 safety glasses whenever cutting steel hinge pins, trimming 3D-printed supports, or soldering.
2. **Adult Supervision:** Have an adult supervise all soldering, hot gluing, and 3D printing.
3. **Battery Removed While Wiring:** Keep the `18650` battery **out of its holder** (and master switch **OFF**) until every wire is finished and checked with a multimeter.
4. **Zero Live Insects:** Use only dried, non-living preserved insect specimens and 1:1 models.

---

## Phase 1: 3D Print All 9 Parts (`cad/stl/`)

Load the ready-to-print `.stl` files from `cad/stl/` into your slicer (Bambu Studio, PrusaSlicer, or Cura) using **1.75 mm White PLA** (`0.20 mm` layer height, `20%` infill, `3` wall loops):

| STL File | Print Orientation | Supports Needed? | What It Is |
| :--- | :--- | :---: | :--- |
| `1_tunnel_body_200mm.stl` | Upright on floor | **Yes — Touching Buildplate Only** | Main 200 mm tunnel, 77.6 mm chimney, ceiling stop lip, chute rails, & solenoid bracket |
| `2_camera_lid_nicla.stl` | Flat top face down (pre-flipped) | **None** | Holds Arduino Nicla Vision face-down 45 mm above tunnel floor |
| `3_led_diffuser_ring.stl` | Flat disc on bed | **None** | Thin 1.0 mm white PLA diffuser under the 70 mm Adafruit `#5138` LED ring |
| `4_flip_up_diverter_gate.stl` | Flat face down, pull horn up (pre-flipped) | **None** | `50x38 mm` gate that lies flat for bees & flips UP `31°` to seal ceiling for pests |
| `5_one_way_v_funnel.stl` | Wide rim flat on bed | **None** | Snap-in one-way V-funnel so deflected pests cannot fly back out |
| `6_side_electronics_box.stl` | Back wall flat on bed | **None** | Protruding side enclosure for `18650`, `TP4056`, `MT3608`, & `IRF520` |
| `7_side_electronics_lid.stl` | Flat on bed | **None** | Protective 4-ear cover lid for the Side Electronics Box |
| `8_ventilated_catch_box.stl` | Base flat on bed | **None** | Slide-on under-porch catch box with 2.0 mm air slits |
| `9_test_spools_and_sleds.stl` | Flat on bed | **None** | `32 mm` & `64 mm` TT-motor spools + 4 notched blind-trial specimen sleds |

---

## Phase 2: Mechanical Assembly (Tunnel, Flip-Up Gate, Solenoid & Chimney)

### Step 1: Clean & Dry-Fit the Tunnel
1. Pop off the buildplate support material from underneath `1_tunnel_body_200mm.stl` (under the drop-chute collar and rear solenoid bracket).
2. Test-slide `8_ventilated_catch_box.stl` onto the T-rails at the bottom of the drop chute—it should slide on and off smoothly from the front. Drop `5_one_way_v_funnel.stl` into the top mouth of the chute collar so its narrow slot points down into the catch box.

### Step 2: Install the `31°` Flip-Up Diverter Gate
1. Cut a **`56 mm`** straight piece of **`2.0 mm` stainless steel round rod**.
2. Hold `4_flip_up_diverter_gate.stl` inside the tunnel's floor opening (`x = 120..170 mm`) with its **small pull-lever horn pointing straight DOWN** through the rear clearance slot behind the floor hole.
3. Slide the `2.0 mm` steel axle rod through the outer tunnel wall hole, through the gate's rear pivot barrel, and out the far wall hole. Put a tiny dot of hot glue on both outer pin tips so the axle cannot slide out.
4. **Finger Check:**
   - Let go of the gate: gravity should let its front edge rest **completely flat** on the front floor lip, covering the catch-box hole like a smooth bridge.
   - Push the bottom lever horn **backward** (toward the hive exit) by `~5 mm`: the gate must swing **UPWARD `31°` (`\`)** until its top edge presses firmly against the **Ceiling Stop Lip** inside the tunnel roof, sealing 100% of the airway!

### Step 3: Mount & Link the 5V Push-Pull Solenoid (`Adafruit #412`)
1. Place the **5V Mini Push-Pull Solenoid** onto the under-floor bracket directly behind the gate's downward lever horn, with the **movable plunger pointing forward** toward the lever horn.
2. Secure the solenoid using two `M2` / `M2.5` screws through the bottom holes **or** thread two small 4-inch nylon zip ties through the built-in zip-tie slots around the solenoid body and pull tight.
3. Bend a **`~28 mm` Z-shaped pull link** from stiff `1.0–1.2 mm` craft/paperclip wire. Hook one end through the hole in the solenoid plunger tip and the other end through the `1.9 mm` hole at the bottom of the gate's lever horn.
4. **Spring Check:** Push the solenoid plunger inward with your finger: the gate should flip **UP against the ceiling stop lip**. Let go: the solenoid's return spring + gravity should immediately snap the gate **flat onto the floor**!

### Step 4: Mount the Side Electronics Box, LED Ring & Nicla Vision Camera
1. Bolt `6_side_electronics_box.stl` onto the right wall of the tunnel using **two `M3 × 10 mm` screws and M3 nuts** through the pre-aligned wall holes.
2. Drop `3_led_diffuser_ring.stl` onto the inner shelf inside the `71.6 mm` optical chimney.
3. Place the **70 mm Adafruit `#5138` 5V Cool White LED Ring** (LEDs facing **down**!) on top of the diffuser ring, and thread its Red (`+`) and Black (`-`) wires out through the rear chimney wire slot into the Side Electronics Box.
4. Plug three female DuPont jumper wires onto the **Arduino Nicla Vision** (`VIN`, `GND`, and `Pin D0`), seat the board **camera-lens-down** into the square pocket on `2_camera_lid_nicla.stl` (fasten with `M2 × 6 mm` screws or corner foam tape), press the lid onto the top of the chimney, and route the 3 wires neatly into the Side Electronics Box.

---

## Phase 3: Electronics Wiring & Crucial `5.0V` Pre-Tuning

> **CRITICAL RULE BEFORE CONNECTING THE ARDUINO:** A brand-new `MT3608` boost converter often ships set to `12V`–`20V` out of the box, which would instantly damage a `5V` Arduino! **Always tune the `MT3608` to `5.0V` with a multimeter BEFORE wiring its `OUT+` to anything else!**

### Step 1: Wire Solar, `TP4056` Charger & `18650` Battery
1. Leave the `18650` cell **out of the battery holder**.
2. Thread the **1.5W 5V Solar Panel** cable through the top `6.5 mm` hole of the Side Electronics Box:
   - Solder **Solar Red (`+`)** → `TP4056` **`IN+`**
   - Solder **Solar Black (`-`)** → `TP4056` **`IN-`** *(or plug USB-C directly into the `TP4056` USB-C port)*
3. Solder the **18650 Battery Holder**:
   - **Holder Red (`+`)** → `TP4056` **`B+`**
   - **Holder Black (`-`)** → `TP4056` **`B-`**
4. Solder `TP4056` **`OUT+`** (through your mini **Master ON/OFF Switch**) → `MT3608` **`IN+`**, and `TP4056` **`OUT-`** → `MT3608` **`IN-`**.

### Step 2: Tune the `MT3608` Booster to Exact `5.0V`!
1. Insert the charged `3.7V 18650` battery into its holder (`+` button to `+`, flat `-` to spring) and flip the Master Switch **ON**.
2. Touch your **Digital Multimeter** probes (set to `20V DC`) to `MT3608` **`OUT+`** (Red probe) and **`OUT-`** (Black probe).
3. Turn the tiny **brass screw knob** on top of the `MT3608` counter-clockwise/clockwise with a mini flathead screwdriver until the multimeter reads **`5.00V` (±0.05V)**. *(Note: some multi-turn trimpots take 10–15 turns before the voltage starts dropping—keep turning gently until it reaches `5.0V`!)*
4. Flip the Master Switch **OFF** and remove the `18650` battery before continuing.

### Step 3: Wire the `+5V` & `GND` Power Rails + `IRF520` Switch + `1N4007` Diode
1. **+5V Rail (Red `22 AWG` Y-splice from `MT3608 OUT+`):** Connect to three places:
   - **Arduino Nicla Vision `VIN`**
   - **5V Cool White LED Ring Red (`+`)**
   - **IRF520 MOSFET Screw Terminal `VIN` (`V+` input)**
2. **Common Ground Rail (Black `22 AWG` Y-splice from `MT3608 OUT-`):** Connect to three places:
   - **Arduino Nicla Vision `GND`**
   - **5V Cool White LED Ring Black (`-`)**
   - **IRF520 MOSFET Screw Terminal `GND`** *(and/or header `GND` pin)*
3. **Yellow Trigger Wire:** Connect **Arduino Nicla Vision `Pin D0`** → **IRF520 Header Pin `SIG`**.
4. **Solenoid & Parallel `1N4007` Flyback Diode (CRITICAL DIRECTION!):**
   - Take one **`1N4007` diode** (black cylinder with a **silver stripe** at one end).
   - Clamp the **silver-stripe lead** together with one solenoid wire into the **IRF520 `V+` output screw terminal**.
   - Clamp the **non-stripe lead** together with the other solenoid wire into the **IRF520 `V-` output screw terminal**.
   - *(Why: Current flows into the solenoid normally, and when the solenoid shuts off, the reverse spark safely loops through the diode instead of hitting the Arduino!)*
5. Stick the `18650` holder along the upper half of the Side Electronics Box and the `TP4056`, `MT3608`, and `IRF520` along the lower half using double-sided foam mounting tape.

---

## Phase 4: First Power-On, Firmware Upload & Benchtop Track Calibration

1. **Power-On Smoke-Free Check:** Insert the `18650` battery and switch **ON**.
   - The **70 mm White LED Ring** should immediately glow bright white inside the tunnel.
   - Shine sunlight or a bright lamp on the solar panel: the `TP4056` charging LED should glow Red (charging) or Blue/Green (full).
2. **Upload Firmware:** Plug your USB-C data cable into the **Arduino Nicla Vision**, open `ApisSentry_Firmware.ino` in Arduino IDE (making sure `nicla::enable3V3LDO();` is in `setup()` so `Pin D0` outputs `3.3V`!), and upload.
3. **Calibrate the `50 cm` Speed Test Track:**
   - Tape the tunnel flat on a level table and place two strips of **blue painter's tape `50 cm` (`0.50 m`) apart** in front of the entrance.
   - Glue each preserved specimen onto its matching white PLA notched sled (`1 notch` = Honeybee, `2` = Yellowjacket, `3` = Paper Wasp, `4` = Hornet), making sure wings are tucked narrower than `44 mm`.
   - Mount the `3V–6V TT Gear Motor` `30 cm` past the tunnel exit, press-fit the `32 mm` or `64 mm` 3D-printed spool onto the motor shaft, run clear `10 lb` fishing line through the gate's `1.5 mm` center V-notch to an open U-hook on the sled, and verify stopwatch times across the `50 cm` tape marks:
     - **`0.2 m/s`:** `32 mm` spool + `3V` (`2× AA`) → **`2.50 seconds`** across `50 cm`
     - **`0.5 m/s`:** `32 mm` spool + `6V` (`4× AA`) → **`1.00 second`** across `50 cm`
     - **`1.0 m/s`:** `64 mm` spool + `6V` (`4× AA`) → **`0.50 seconds`** across `50 cm`
   - Fasten `7_side_electronics_lid.stl` onto the 4 corner ears with `M3 × 8 mm` screws once testing is ready!
