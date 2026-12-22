# ApisSentry v2 — Complete Master Bill of Materials (Every Single Part)

Every part, fastener, wire, test-track item, specimen, and workbench consumable needed to build and test **ApisSentry v2 (Flip-Up Ceiling-Sealing Diverter Gate)**.

## 1. Electronics, Power & Actuation Parts

| # | Category | Part Name & Exact Spec | Qty | Role in ApisSentry (Simple Language) | Status | Est. Price | Where to Buy / Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |
| 1 | AI Camera | **Arduino Nicla Vision** (`ABX00051`, STM32H747 + 2MP cam) | 1 | The AI Brain & Eye: takes 96x96 photos & runs FOMO AI offline | On Hand | ~$53 (Owned) | [Arduino Store](https://store-usa.arduino.cc/products/nicla-vision) |
| 2 | Tunnel Light | **Adafruit Cool White LED Ring Light PCB** (`#5138`, 70mm OD, 5V 2-wire) | 1 | Steady shadow-free white ring light inside chimney (always on) | On Hand | ~$8.50 (Owned) | [Adafruit #5138](https://www.adafruit.com/product/5138) |
| 3 | Gate Magnet | **5V Mini Push-Pull Solenoid** (`Adafruit #412`, 10mm stroke w/ spring) | 1 | Electric magnet that pulls bottom lever to flip gate UP 31 deg | On Hand | ~$5–$7.50 (Owned) | [Adafruit #412](https://www.adafruit.com/product/412) |
| 4 | Solar Panel | **1.5W 5V Polycrystalline Solar Panel** (`100x100 mm`, USB-C / 2-wire) | 1 | Sits on hive roof & turns sunlight into 5V charging power | On Hand | ~$8–$13 (Owned) | [Walmart / Amazon](https://www.walmart.com/ip/Type-C-Solar-Panel-1-5w-5V-Polycrystalline-Square-100x100mm-Panel-300mA-Output-55g-Lightweight-1m-Cable-Ipx4-Waterproof-PET-Laminated-for/13554246204) |
| 5 | Main Battery | **3.7V 18650 Rechargeable Li-Ion Cell** (`2600 mAh`, e.g., UltraLast) | 1 | Backup fuel tank storing ~3 days of off-grid power | On Hand | ~$10–$12 (Owned) | [Ace Hardware](https://www.acehardware.com/departments/lighting-and-electrical/batteries/specialty-batteries/3005847) |
| 6 | Power Switch | **IRF520 MOSFET Driver Module** (`3.3V/5V` logic input, screw terminals) | 1 | Fast electronic power switch triggered by Arduino Pin `D0` | Order | ~$6–$8 | [Amazon](https://www.amazon.com/dp/B09C1V9T7T) |
| 7 | Spark Valve | **1N4007 Rectifier / Flyback Diode** (`1A 1000V`, axial) | 1 (pack) | One-way valve wired across solenoid (`silver stripe -> V+`) | Order | ~$5.99 | [Amazon](https://www.amazon.com/dp/B01AOX72D0) |
| 8 | Charger Board | **TP4056 USB-C 5V 1A Li-Ion Charger Module** (with `DW01` protection) | 1 (pack) | Safely charges 18650 from solar & stops over-charge/drain | Order | ~$6–$8 | [Amazon](https://www.amazon.com/dp/B07CZWDT8M) |
| 9 | Battery Cradle | **18650 Single-Cell Battery Holder** (with Red `B+` / Black `B-` leads) | 1 (pack) | Holds the 18650 battery inside the Side Electronics Box | Order | ~$6–$7 | [Amazon](https://www.amazon.com/dp/B0721Y3NDQ) |
| 10 | 5V Booster | **MT3608 DC-DC Step-Up Boost Converter** (`2A` adjustable trimpot) | 1 (pack) | Boosts 3.7V battery to steady `5.0V` so magnet snaps fast | Order | ~$6–$8 | [Amazon](https://www.amazon.com/dp/B089Y7NDCR) |
| 11 | Master ON/OFF | **Mini SPST Rocker or Slide Toggle Switch** (or inline switch on `OUT+`) | 1 | Lets you switch battery power OFF safely while wiring/storing | Order / Local | ~$4–$6 | [Amazon](https://www.amazon.com/s?k=mini+inline+slide+toggle+switch+dc+12v) |
| 12 | USB-C Cable | **USB-C Data Sync Cable** (data-capable, not charge-only) | 1 | Connects Nicla Vision to laptop to upload code & record video | Common / Home | $0–$6 | Home / Amazon |

## 2. 3D-Printing, Mechanical & Fastener Parts (Every Screw, Rod & Wire)

| # | Category | Part Name & Exact Spec | Qty | Exact Use in Assembly | Status | Est. Price | Where to Buy / Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |
| 13 | 3D Filament | **White PLA Filament (`1.75 mm`, 1 kg spool)** | 1 spool | Prints all 9 STL parts (`tunnel`, `lid`, `diffuser`, `gate`, `V-funnel`, `side box`, `catch box`, `spools & sleds`) | Order | ~$18–$22 | [Amazon (Hatchbox)](https://www.amazon.com/gp/product/B07PGY2JP1) |
| 14 | Hinge Axle | **2.0 mm Diameter 304 Stainless Steel Round Rod** | 1 (`56 mm` cut) | Rear floor hinge axle pin for the `50x38 mm` Flip-Up Diverter Gate | Order | ~$7–$9 | [Amazon](https://www.amazon.com/dp/B07P85DNVM) |
| 15 | Solenoid Link | **1.0–1.2 mm Stiff Steel Wire / Jumbo Paperclip** | 1 (`~28 mm` piece) | Z-bent pull link from 5V solenoid plunger to gate's bottom lever horn | Common / Home | $0–$2 | Jumbo paperclip / craft wire |
| 16 | Hookup Wire | **22 AWG Flexible Silicone Wire** (Red, Black, & Yellow/Green) | 1 kit | Red (`+5V/B+`), Black (`GND/B-`), Yellow (`Pin D0 -> MOSFET SIG`) | Order | ~$12–$16 | [Amazon](https://www.amazon.com/dp/B08GFLT4K3) |
| 17 | Female Jumpers | **2.54 mm DuPont Female Jumper Wires** (strip one end) | 4 wires | Plugs cleanly onto `Nicla Vision` (`VIN`, `GND`, `D0`) & `IRF520` (`SIG`, `GND`) | Order / Kit | ~$5–$7 | [Amazon](https://www.amazon.com/s?k=dupont+female+to+female+jumper+wires) |
| 18 | Wire Insulation | **Heat-Shrink Tubing Assortment** (`2 mm – 4 mm`) or Electrical Tape | 1 pack | Insulates Y-splices on `+5V` rail, `GND` rail, and `1N4007` diode leads | Order / Local | ~$5–$7 | Hardware store / Amazon |
| 19 | Metric Screws | **M2 / M2.5 / M3 Metric Screw & Nut Assortment Kit** | 1 kit | `4x M2x6` (Nicla lid), `2x M2/M2.5` (solenoid), `2x M3x10 + nuts` (side box to tunnel), `4x M3x8` (side box lid) | Order | ~$10–$16 | [Amazon](https://www.amazon.com/s?k=M2+M2.5+M3+metric+screw+nut+assortment+kit) |
| 20 | Zip Ties & Tape | **Small 4-inch Nylon Zip Ties + Double-Sided Foam Mounting Tape** | 6 ties + strip | Backup strap slots on solenoid bracket + sticks PCBs neatly inside Side Box | Common / Home | $0–$5 | Hardware store / Home |
| 21 | Hive Screws | **#6 x 5/8" (or M4 x 16 mm) Wood Screws** | 4 screws | Mounts rear tunnel flanges to wooden Langstroth hive or fair display base | Common / Home | $0–$3 | Hardware store / Home |

## 3. Calibrated Speed Test Track & Non-Living Specimens (120 Blind Trials)

| # | Category | Part Name & Exact Spec | Qty | Exact Use in Benchtop Speed Testing | Status | Est. Price | Where to Buy / Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |
| 22 | Winch Motor | **3V–6V DC Gearbox TT Motor** (`~200 RPM`, dual-flat shaft) | 1 | Spins the 3D-printed `32 mm` & `64 mm` speed-calibration spools | Order | ~$6–$8 | [Amazon](https://www.amazon.com/dp/B0BR7S2TRY) |
| 23 | 6V Motor Pack | **4x AA Battery Holder with Switch** (`6V` output) | 1 | Powers TT motor at `6V` (`0.5 m/s` w/ 32mm spool, `1.0 m/s` w/ 64mm spool) | On Hand | Owned | [Adafruit #830](https://www.adafruit.com/product/830) |
| 24 | 3V Motor Pack | **2x AA Battery Holder with Switch** + **4x AA Alkaline Cells** | 1 + 4 cells | Powers TT motor at `3V` (`0.2 m/s` w/ 32mm spool) | Order / Local | ~$5–$8 | Hardware store / Amazon |
| 25 | Tow Line | **Clear 10 lb Monofilament Fishing Line** | 1 spool | Practically invisible tow line pulling the 4 notched white PLA sleds | Order | ~$6–$10 | [Amazon](https://amazon.com/dp/B0036DS5GE) |
| 26 | Runway Tape | **Blue Painter's Tape + Metric Ruler / Stopwatch (Phone)** | 1 roll | Marks exact `50 cm` Start & Finish timing lines (`2.5s / 1.0s / 0.5s`) | Common / Home | $0–$4 | Home / Hardware store |
| 27 | Bee Specimens | **Unmounted Dried Honeybees** (*Apis mellifera*) | 3–6 | Safe non-living pollinators glued to `1-notch` white sled (60 trials) | Order | ~$6–$10 | [Michaels MakerPlace](https://www.michaels.com/makerplace/product/real-dried-and-preserved-honeybees-great-for-photography-crafts-or-art-honey-bee-mummified-specimen-316864291036233728) |
| 28 | Yellowjackets | **Unmounted Dried Western Yellowjackets** (*Vespula pensylvanica*) | 2–6 | Local CA predator glued to `2-notch` white sled (20 trials) | Order | ~$11–$20 | [Etsy / eBay Entomology](https://www.etsy.com/market/real_yellow_jacket_wasp_specimen) |
| 29 | Paper Wasps | **Unmounted Dry-Preserved Paper Wasps** (*Polistes* sp.) | 2–3 | Orchard predator glued to `3-notch` white sled (tuck wings < 44 mm) | Order | ~$11–$18 | [BugsDirect](https://www.bugsdirect.com/products/polistes-tenebricosus-spread) |
| 30 | Hornets | **Unmounted Dry-Preserved Hornets** (*Vespa* sp., + 1:1 backup model) | 2 | Invasive predator glued to `4-notch` white sled (20 trials) | Order | ~$27 | [BugsDirect](https://www.bugsdirect.com/en-us/products/vespa-analis-spread) |

## 4. Required Workbench Tools (Check at Home / School Makerspace)

| Tool | Why You Need It |
| :--- | :--- |
| **Digital Multimeter** | **CRITICAL:** Used to tune the `MT3608` brass screw to **exact `5.0V`** *before* wiring the Arduino, and to record the 3-day solar battery voltage! |
| **Soldering Iron + Lead-Free Solder** | Solders wires to `TP4056`, `MT3608`, `1N4007` diode, and Y-power rails (with adult supervision). |
| **Mini Precision Flathead Screwdriver** | Turns the tiny brass voltage-adjust screw on `MT3608` and tightens the `IRF520` blue screw terminals. |
| **Wire Strippers, Flush Cutters & Pliers** | Strips `22 AWG` silicone wire, cuts the `56 mm` hinge pin, and bends the `28 mm` solenoid pull link + sled open U-hook. |
| **Hot Glue Gun / Clear Craft Glue** | Puts a tiny retaining dot on the outer ends of the `2 mm` hinge pin and glues preserved specimens onto the 4 white sleds. |
| **ANSI Z87.1 Safety Glasses** | Worn during all wire cutting, hinge-pin cutting, soldering, and 3D-print support removal. |
