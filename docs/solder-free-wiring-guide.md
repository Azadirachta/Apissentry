# ApisSentry v2 — 100% Solder-Free Wiring & Assembly Guide

Build the entire **ApisSentry** electronic system with **zero soldering** using your **WAGO `221-415` 5-Port Lever-Nuts (`B07WC2XBMK`)**, **Fermerry `22 AWG` wire (`B089CQHRDT`)**, **DuPont female jumper wires (`B01EV70C78`)**, and two simple plug/clip parts.

![ApisSentry 100% Solder-Free Connected Assembly](images/apissentry-solder-free-assembly.png)

![ApisSentry 100% Solder-Free Pin-to-Pin Wiring](images/apissentry-solder-free-wiring.png)

---

## 1. What the "Other Two" Solder-Free Parts Actually Do (Simple Explanation)

### Part A — `18650 Battery Shield V3` ([ACEIRMC `B0DFYDCGHP`](https://www.amazon.com/dp/B0DFYDCGHP) or [diymore `B0784FPF8J`](https://www.amazon.com/dp/B0784FPF8J)) + `USB-C to Micro-USB Adapter` ([JXMOX `B07GH5KJH2`](https://www.amazon.com/dp/B07GH5KJH2)) + `USB-A 5V 2-Wire Pigtail` ([`B0BS6WHP3R`](https://www.amazon.com/dp/B0BS6WHP3R))
- **What it replaces:** Instead of soldering 8 wires across 4 separate parts (`TP4056` charger + `18650` holder + `MT3608` 5V booster + power switch), this **single ready-made board** already has all 4 combined on one PCB!
- **How it connects:**
  1. Your **`1.5W 5V Solar Panel`** plugs into the **`18650 Battery Shield V3` Micro-USB charging input port** (using the tiny **USB-C Female to Micro-USB Male adapter** if your solar cable ends in a USB-C plug).
  2. Your **`3.7V 18650` battery** snaps straight into the clip on the board (`+` to `+`, `-` to `-`).
  3. Its built-in **`5.0V` booster** is already set at the factory to `5.0V` (no multimeter screwdriver tuning required!).
  4. You plug the **`USB-A to 2-Wire Pigtail Cable`** into the big silver **USB-A `5V` output port** on the end of the board. That cable gives you two bare wires (**Red = `+5V`**, **Black = `GND`**) ready to snap straight into your two **WAGO `221-415`** blocks!

### Part B — `Mini Alligator-Clip-to-DuPont Jumper Leads` ([Amazon `B07CXTSX8R`](https://www.amazon.com/dp/B07CXTSX8R))
- **Why you need them:** Your **`70 mm` Adafruit `#5138` Cool White LED Ring** (and the **`TT Gear Motor`** on the speed test track) do not have USB ports or screw terminals—they just have flat metal copper pads (`+` and `-` on the LED ring, and two little brass loops on the motor).
- **How they connect:**
  1. One end of the wire is a tiny insulated **spring-loaded alligator jaw** that bites tightly onto the `+` copper pad (Red clip) and `-` copper pad (Black clip) of the LED ring—**no soldering needed**! *(Wrap a small piece of electrical tape over each clip so the two jaws can never touch.)*
  2. On the other end of those two wires, snip off (or strip `10 mm` of) the tip and clamp the **Red wire into WAGO Block #1 (`+5V`)** and the **Black wire into WAGO Block #2 (`GND`)**.
  3. Use two more clips from the same pack on your benchtop test track to clip onto the two brass tabs of the **`3V–6V TT Gear Motor`**!

---

## 2. Exact Port-by-Port WAGO & Screw-Terminal Map (Every Single Wire!)

You will use **two** of your **WAGO `221-415` (5-lever)** blocks from box `B07WC2XBMK`:
- Label one block **`+5V` (RED HUB)** and the second block **`GND` (BLACK HUB)**.
- Strip about **`10–11 mm`** (`3/8 inch` — there is a strip-length guide printed right on the side of every WAGO 221!) of insulation off any wire going into a WAGO lever, flip the orange lever UP, push the bare copper all the way in, and snap the orange lever DOWN.

### Block 1 — WAGO `221-415` `#1` (`+5V` RED POWER HUB)
| WAGO Lever # | Wire Color & Type | Where the Other End Connects |
| :---: | :--- | :--- |
| **Lever 1** | **Red wire** from `USB-A 5V Pigtail` | Plugged into `5V` USB-A output port of **`18650 Battery Shield V3`** |
| **Lever 2** | **Red Mini-Alligator wire** (stripped end in WAGO) | Red alligator clip bites onto **`+5V` pad** of **`70 mm` White LED Ring** |
| **Lever 3** | **Red Female DuPont wire** (cut & strip 1 end for WAGO) | Black female socket plugs onto **Arduino Nicla Vision `VIN` pin** |
| **Lever 4** | **Red `22 AWG` Fermerry wire** (strip both ends) | Clamped under **`IRF520 MOSFET` blue screw terminal `VIN`** |
| **Lever 5** | *(Leave empty — spare `+5V` test port!)* | — |

### Block 2 — WAGO `221-415` `#2` (`GND` BLACK GROUND HUB)
| WAGO Lever # | Wire Color & Type | Where the Other End Connects |
| :---: | :--- | :--- |
| **Lever 1** | **Black wire** from `USB-A 5V Pigtail` | Plugged into `5V` USB-A output port of **`18650 Battery Shield V3`** |
| **Lever 2** | **Black Mini-Alligator wire** (stripped end in WAGO) | Black alligator clip bites onto **`GND (-)` pad** of **`70 mm` White LED Ring** |
| **Lever 3** | **Black Female DuPont wire** (cut & strip 1 end for WAGO) | Black female socket plugs onto **Arduino Nicla Vision `GND` pin** |
| **Lever 4** | **Black `22 AWG` Fermerry wire** (strip both ends) | Clamped under **`IRF520 MOSFET` blue screw terminal `GND`** |
| **Lever 5** | *(Leave empty — spare `GND` test port!)* | — |

### Signal & Solenoid Connections (Zero WAGO Needed — Direct Plug & Screw!)
1. **Trigger Signal (`Yellow Female-to-Female DuPont Wire`):**
   - Plug one female end onto **Arduino Nicla Vision `Pin D0`**.
   - Plug the other female end onto **`IRF520 MOSFET` male header pin `SIG`**.
2. **Solenoid + `1N4007` Spark-Protection Diode (`IRF520` Output Screw Terminals `V+` and `V-`):**
   - Loosen the **`V+`** and **`V-`** screws on the `IRF520` module with a mini screwdriver.
   - Into **`V+`**, slide **one stripped solenoid wire** AND the **`1N4007` diode leg with the SILVER STRIPE**, then tighten the screw firmly.
   - Into **`V-`**, slide **the other stripped solenoid wire** AND the **`1N4007` diode leg WITHOUT the stripe**, then tighten the screw firmly.

---

## 3. Which Side Electronics Box STL to 3D-Print?
- If building this **100% Solder-Free layout**, print **`cad/stl/6b_side_electronics_box_solderfree.stl`** (`142 × 74 × 36 mm`) and **`cad/stl/7b_side_electronics_lid_solderfree.stl`** — they use the exact same `64.0 mm` M3 bolt holes on `1_tunnel_body_200mm.stl`, with extra room inside for the `105 mm` `18650 Battery Shield V3`, USB-A pigtail plug, and both `WAGO 221-415` lever hubs!
