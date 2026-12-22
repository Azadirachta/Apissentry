# ApisSentry v2 — Complete Master Bill of Materials (With Amazon Links for Every Part)

Every electronic module, 3D-printing material, metal rod, wire, screw, test-track item, specimen, and workbench tool needed to build and test **ApisSentry v2 (Flip-Up Ceiling-Sealing Diverter Gate)**, with direct **Amazon links** for every item.

## 1. Electronics, Power & Actuation Parts

| # | Category | Part Name & Exact Spec | Qty | Role in ApisSentry (Simple Language) | Status | Est. Price | Amazon Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |
| 1 | AI Camera | **Arduino Nicla Vision** (`ABX00051`, STM32H747 + 2MP cam) | 1 | The AI Brain & Eye: takes `96x96` frames & runs FOMO AI offline | On Hand | ~$53 (Owned) | [Amazon (`B0B979238K`)](https://www.amazon.com/dp/B0B979238K) |
| 2 | Tunnel Light | **5V Cool White LED Ring Light** (`70 mm` OD, 5V 2-wire; owned `Adafruit #5138`) | 1 | Steady shadow-free white ring light inside chimney (always on) | On Hand | ~$8.50 (Owned) | [Amazon (5V 70mm Ring)](https://www.amazon.com/s?k=5V+cool+white+LED+ring+light+70mm) · [Adafruit `#5138`](https://www.adafruit.com/product/5138) |
| 3 | Gate Magnet | **5V Mini Push-Pull Solenoid** (spring-return, `5V` coil) | 1 | Electric magnet that pulls bottom lever to flip gate UP 31° | On Hand | ~$6–$9 (Owned) | [Amazon (`B0722JK1L1`)](https://www.amazon.com/dp/B0722JK1L1) |
| 4 | Solar Panel | **1.5W–2W 5V Mini DIY Solar Panel** (`~100x100 mm`, 5V leads/USB) | 1 | Sits on hive roof & turns sunlight into 5V charging power | On Hand | ~$8–$13 (Owned) | [Amazon (`B07BMMHMSJ`)](https://www.amazon.com/dp/B07BMMHMSJ) |
| 5 | Main Battery | **3.7V 18650 Rechargeable Li-Ion Cell** (`2600 mAh+`, button top) | 1 | Backup fuel tank storing ~3 days of off-grid power | On Hand | ~$10–$14 (Owned) | [Amazon (`B0D1Y818N8`)](https://www.amazon.com/dp/B0D1Y818N8) |
| 6 | Power Switch | **HiLetgo IRF520 MOSFET Driver Module** (`3.3V/5V` logic, screw terminals) | 1 | Fast electronic power switch triggered by Arduino `Pin D0` | Order | ~$6–$8 | [Amazon (`B01I1J14MO`)](https://www.amazon.com/dp/B01I1J14MO) |
| 7 | Spark Valve | **Chanzon / BOJACK 1N4007 Rectifier Diode** (`1A 1000V`, DO-41 axial) | 1 (pack) | One-way spark valve wired across solenoid (`silver stripe -> V+`) | Order | ~$5.99–$6.99 | [Amazon Chanzon (`B079KBFKK5`)](https://www.amazon.com/dp/B079KBFKK5) · [Amazon BOJACK (`B07Q6J9TNW`)](https://www.amazon.com/dp/B07Q6J9TNW) |
| 8 | Charger Board | **TP4056 Type-C USB-C 5V 1A Li-Ion Charger Module** (with protection) | 1 (pack) | Safely charges `18650` from solar & stops over-charge/drain | Order | ~$6–$8 | [Amazon (`B08F7QSLN7`)](https://www.amazon.com/dp/B08F7QSLN7) |
| 9 | Battery Cradle | **18650 Single-Cell Battery Holder** (with Red `B+` / Black `B-` leads) | 1 (pack) | Holds the `18650` battery inside the Side Electronics Box | Order | ~$6–$7 | [Amazon (`B0721Y3NDQ`)](https://www.amazon.com/dp/B0721Y3NDQ) |
| 10 | 5V Booster | **MT3608 DC-DC Step-Up Boost Converter** (`2A` adjustable trimpot) | 1 (pack) | Boosts `3.7V` battery to steady `5.0V` so magnet snaps fast | Order | ~$6–$8 | [Amazon (`B089Y7NDCR`)](https://www.amazon.com/dp/B089Y7NDCR) |
| 11 | Master ON/OFF | **Pre-Wired Mini SPST Rocker / Toggle Switch** (`ON/OFF` inline on `OUT+`) | 1 (pack) | Lets you switch battery power OFF safely while wiring/storing | Order | ~$6–$8 | [Amazon (`B09SCWWSLH`)](https://www.amazon.com/dp/B09SCWWSLH) |
| 12 | USB-C Cable | **Anker USB-C to USB-A Data Sync Cable** (`3 ft`, data-capable) | 1 | Connects Nicla Vision to laptop to upload code & record video | Home / Order | ~$6–$9 | [Amazon (`B01HF0YGCK`)](https://www.amazon.com/dp/B01HF0YGCK) |

## 2. 3D-Printing, Mechanical & Fastener Parts (Every Screw, Rod & Wire)

| # | Category | Part Name & Exact Spec | Qty | Exact Use in Assembly | Status | Est. Price | Amazon Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |
| 13 | 3D Filament | **OVERTURE White PLA Filament** (`1.75 mm`, 1 kg spool, Matte White) | 1 spool | Prints all 9 STL parts (`tunnel`, `lid`, `diffuser`, `gate`, `V-funnel`, `side box`, `catch box`, `spools & sleds`) | Order | ~$19–$22 | [Amazon (`B089S1HB8K`)](https://www.amazon.com/dp/B089S1HB8K) |
| 14 | Hinge Axle | **uxcell 2.0 mm × 250 mm 304 Stainless Steel Solid Round Rod** | 1 (`56 mm` cut) | Rear floor hinge axle pin for the `50x38 mm` Flip-Up Diverter Gate | Order | ~$7–$9 | [Amazon (`B082ZPMNDR`)](https://www.amazon.com/dp/B082ZPMNDR) |
| 15 | Solenoid Link | **1.0 mm Stiff Steel Wire / Amazon Basics Jumbo Paperclips** | 1 (`~28 mm` piece) | Z-bent pull link from 5V solenoid plunger to gate's bottom lever horn | Home / Order | ~$4–$6 | [Amazon (`B074K7NQVQ`)](https://www.amazon.com/dp/B074K7NQVQ) |
| 16 | Hookup Wire | **Fermerry 22 AWG Stranded Silicone Wire Kit** (`B089CQHRDT`, 6 Colors: Red, Black, Yellow, etc.) | 1 box kit | Red (`+5V/B+`), Black (`GND/B-`), Yellow (`Pin D0 -> MOSFET SIG`) | Ordered | ~$10–$13 | [Amazon Fermerry (`B089CQHRDT`)](https://www.amazon.com/dp/B089CQHRDT) |
| 17 | Female Jumpers | **ELEGOO 120pcs 2.54 mm DuPont Jumper Wires** (strip one end) | 4 wires | Plugs cleanly onto `Nicla Vision` (`VIN`, `GND`, `D0`) & `IRF520` (`SIG`, `GND`) | Order | ~$6–$8 | [Amazon (`B01EV70C78`)](https://www.amazon.com/dp/B01EV70C78) |
| 18 | Wire Insulation | **Eventronic Heat-Shrink Tubing Assortment Kit** (`2 mm – 4 mm`) | 1 kit | Insulates Y-splices on `+5V` rail, `GND` rail, and `1N4007` diode leads | Order | ~$6–$8 | [Amazon (`B071D7LJ31`)](https://www.amazon.com/dp/B071D7LJ31) |
| 19 | Metric Screws | **M2 / M2.5 / M3 Stainless Steel Screw & Nut Assortment Kit** | 1 kit | `4x M2x6` (Nicla lid), `2x M2/M2.5` (solenoid), `2x M3x10 + nuts` (side box to tunnel), `4x M3x8` (side box lid) | Order | ~$10–$15 | [Amazon (`B075QKR167`)](https://www.amazon.com/dp/B075QKR167) |
| 20 | Zip Ties & Tape | **4-Inch Nylon Cable Zip Ties + Scotch Double-Sided Foam Mounting Tape** | 6 ties + strip | Backup strap slots on solenoid bracket + mounts PCBs neatly inside Side Box | Home / Order | ~$5–$10 | [Amazon Zip Ties (`B0GCP48DD7`)](https://www.amazon.com/dp/B0GCP48DD7) · [Amazon Tape (`B00004Z4A8`)](https://www.amazon.com/dp/B00004Z4A8) |
| 21 | Hive Screws | **#6 × 5/8" Flat-Head Phillips Wood Screws** | 4 screws | Mounts rear tunnel flanges to wooden Langstroth hive or fair display base | Home / Order | ~$5–$7 | [Amazon (`B00MKOIBXM`)](https://www.amazon.com/dp/B00MKOIBXM) |

## 3. Calibrated Speed Test Track & Non-Living Specimens (120 Blind Trials)

| # | Category | Part Name & Exact Spec | Qty | Exact Use in Benchtop Speed Testing | Status | Est. Price | Amazon Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- | :--- |
| 22 | Winch Motor | **3V–6V DC Gearbox TT Motor** (`1:48`, `~200 RPM`, dual-flat shaft) | 1 | Spins the 3D-printed `32 mm` & `64 mm` speed-calibration spools | Order | ~$6–$8 | [Amazon (`B0BR7S2TRY`)](https://www.amazon.com/dp/B0BR7S2TRY) |
| 23 | 6V Motor Pack | **4× AA (6V) Enclosed Battery Holder with ON/OFF Switch** | 1 | Powers TT motor at `6V` (`0.5 m/s` w/ `32 mm` spool, `1.0 m/s` w/ `64 mm` spool) | On Hand | ~$5–$7 (Owned) | [Amazon (`B07L9M6VZK`)](https://www.amazon.com/dp/B07L9M6VZK) |
| 24 | 3V Motor Pack | **2× AA (3V) Battery Holder with Switch + AA Alkaline Batteries** | 1 + 4 cells | Powers TT motor at `3V` (`0.2 m/s` w/ `32 mm` spool) | Order | ~$6–$12 | [Amazon Holder (`B071RVP5D8`)](https://www.amazon.com/dp/B071RVP5D8) · [Amazon AA (`B00MNV8E0C`)](https://www.amazon.com/dp/B00MNV8E0C) |
| 25 | Tow Line | **Berkley Trilene XL Clear 10 lb Monofilament Fishing Line** | 1 spool | Practically invisible tow line pulling the 4 notched white PLA sleds | Order | ~$6–$9 | [Amazon (`B0091HDDWK`)](https://www.amazon.com/dp/B0091HDDWK) |
| 26 | Runway Tape | **ScotchBlue Painter's Tape (`0.94"`)** (+ ruler & phone stopwatch) | 1 roll | Marks exact `50 cm` Start & Finish timing lines (`2.50s / 1.00s / 0.50s`) | Home / Order | ~$5–$7 | [Amazon (`B089NYWHJ5`)](https://www.amazon.com/dp/B089NYWHJ5) |
| 27 | Bee Specimens | **Honeybee Specimen / 1:1 Scale Model** (*Apis mellifera*) | 3–6 | Safe non-living pollinators on `1-notch` white sled (60 blind trials) | Order | ~$6–$12 | [Amazon Dried Search](https://www.amazon.com/s?k=dried+preserved+honey+bee+specimen) · [Amazon Model (`B000RGR4TM`)](https://www.amazon.com/dp/B000RGR4TM) |
| 28 | Yellowjackets | **Western Yellowjacket / Wasp Specimen** (*Vespula*) | 2–6 | Local CA predator on `2-notch` white sled (20 blind trials) | Order | ~$10–$18 | [Amazon (`B07LBKQX5Q`)](https://www.amazon.com/dp/B07LBKQX5Q) · [Amazon Search](https://www.amazon.com/s?k=real+yellowjacket+wasp+specimen) |
| 29 | Paper Wasps | **Paper Wasp Dry/Resin Specimen** (*Polistes* sp.) | 2–3 | Orchard predator on `3-notch` white sled (tuck wings `< 44 mm`) | Order | ~$11–$18 | [Amazon Search](https://www.amazon.com/s?k=real+paper+wasp+insect+specimen) · [Amazon Wasp (`B07LBKQX5Q`)](https://www.amazon.com/dp/B07LBKQX5Q) |
| 30 | Hornets | **Real Asian Hornet Specimen / 1:1 Model** (*Vespa* sp.) | 2 | Invasive predator on `4-notch` white sled (20 blind trials) | Order | ~$15–$27 | [Amazon (`B0FJ2BBSGP`)](https://www.amazon.com/dp/B0FJ2BBSGP) · [Amazon Search](https://www.amazon.com/s?k=real+asian+hornet+specimen) |

> **Note on Unmounted Dried Insects (#27–#30):** Amazon primarily sells real stinging insects encased in clear resin blocks (`B07LBKQX5Q`, `B0FJ2BBSGP`) or 1:1 educational models (`B000RGR4TM`). For lightweight **unmounted** dried specimens to glue directly onto the `10 × 15 mm` white sleds, entomology suppliers like [Michaels MakerPlace (Dried Honeybees)](https://www.michaels.com/makerplace/product/real-dried-and-preserved-honeybees-great-for-photography-crafts-or-art-honey-bee-mummified-specimen-316864291036233728) and [BugsDirect (*Polistes* & *Vespa*)](https://www.bugsdirect.com/en-us/products/vespa-analis-spread) are also great direct backups.

## 4. Workbench Tools (With Amazon Links if Needed)

| Tool | Why You Need It | Amazon Link |
| :--- | :--- | :--- |
| **Digital Multimeter** (`AstroAI AM33D`) | **CRITICAL:** Tunes `MT3608` trimpot to **exact `5.00V`** *before* wiring the Arduino, and logs 3-day solar voltage | [Amazon (`B01ISAMUA6`)](https://www.amazon.com/dp/B01ISAMUA6) |
| **Soldering Iron Kit** (`Plusivo 60W` w/ solder) | Solders wires to `TP4056`, `MT3608`, `1N4007` diode, and Y-power rails (with adult supervision) | [Amazon (`B07XKZVG8Z`)](https://www.amazon.com/dp/B07XKZVG8Z) |
| **Mini Precision Screwdriver Set** (`Klein Tools`) | Turns the tiny brass voltage-adjust screw on `MT3608` and tightens `IRF520` screw terminals | [Amazon (`B0B2KW1FQ9`)](https://www.amazon.com/dp/B0B2KW1FQ9) |
| **Wire Strippers & Flush Cutters** (`Irwin` / `Hakko`) | Strips `22 AWG` wire, cuts `56 mm` hinge rod, and bends `28 mm` solenoid pull link + sled U-hook | [Amazon Stripper (`B000OQ21CA`)](https://www.amazon.com/dp/B000OQ21CA) · [Amazon Cutter (`B00FZPDG1K`)](https://www.amazon.com/dp/B00FZPDG1K) |
| **Mini Hot Glue Gun Kit** (`Surebonder`) | Retains outer tips of `2 mm` steel hinge pin and attaches specimens onto white sleds | [Amazon (`B001AQRLM8`)](https://www.amazon.com/dp/B001AQRLM8) |
| **ANSI Z87.1 Safety Glasses** (`3M Virtua CCS`) | Worn during all wire/rod cutting, soldering, and 3D-print support removal | [Amazon (`B00AEY4PKS`)](https://www.amazon.com/dp/B00AEY4PKS) |

## 5. Optional 100% Solder-Free Build Parts (Zero Soldering Iron Required)

See [`docs/solder-free-wiring-guide.md`](solder-free-wiring-guide.md) for the complete connected assembly & port-by-port WAGO lever map.

| # | Category | Part Name & Exact Spec | Qty | What It Replaces / How It Connects | Status | Amazon Link |
| :- | :--- | :--- | :-: | :--- | :--- | :--- |
| SF-1 | Wire Hubs | **WAGO `221-415` 5-Port Lever-Nut Connectors** | 2 blocks (from 25-pk) | Replaces soldered `+5V` & `GND` Y-splices (flip orange levers to clamp `22 AWG` wires) | On Hand (Ordered) | [Amazon (`B07WC2XBMK`)](https://www.amazon.com/dp/B07WC2XBMK) |
| SF-2 | Power Board | **1-Cell `18650 Battery Shield V3`** (`5V` USB-A out + Micro-USB charge in + switch) | 1 | Replaces separate `TP4056` + `18650 holder` + `MT3608` + `Switch` on one pre-soldered PCB | Optional Swap (In Stock) | [Amazon ACEIRMC 2-Pk (`B0DFYDCGHP`)](https://www.amazon.com/dp/B0DFYDCGHP) · [diymore (`B0784FPF8J`)](https://www.amazon.com/dp/B0784FPF8J) |
| SF-2b | Solar Adapter | **USB-C Female to Micro-USB Male Adapter** *(needed if solar panel has USB-C plug)* | 1 | Lets your USB-C `1.5W 5V` solar cable plug directly into the `18650 V3 Shield` Micro-USB port | Optional Swap (In Stock) | [Amazon JXMOX (`B07GH5KJH2`)](https://www.amazon.com/dp/B07GH5KJH2) · [ABCPOW (`B0GRV7KD7T`)](https://www.amazon.com/dp/B0GRV7KD7T) |
| SF-3 | 5V Pigtail | **USB-A Male to 2-Wire (`Red +5V / Black GND`) Pigtail Cable** | 1 | Plugs into `18650 Shield V3` USB-A output and feeds `+5V` & `GND` straight into WAGO Levers #1 | Optional Swap (In Stock) | [Amazon (`B0BS6WHP3R`)](https://www.amazon.com/dp/B0BS6WHP3R) |
| SF-4 | Pad Clips | **Mini Alligator-Clip-to-DuPont Jumper Leads** | 4 leads (from pack) | Clips onto bare `+`/`-` pads of `70 mm` LED Ring & brass tabs of `TT Gear Motor` without solder | Optional Swap (In Stock) | [Amazon (`B07CXTSX8R`)](https://www.amazon.com/dp/B07CXTSX8R) |
