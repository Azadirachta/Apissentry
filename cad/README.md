# CAD & 3D Printing Guide (Version 2 — Flip-Up Ceiling-Sealing Diverter)

## Files
- **`apissentry_tunnel_v2.scad`** — Complete 200 mm optical flight tunnel (`44 x 26 mm` inside), 45 mm camera chimney (`x = 40 mm`), `80 mm` reaction runway, **Flip-Up Ceiling-Sealing Diverter Gate** (`50 x 38 x 1.5 mm`, pivots **UP 31.3 degrees** `\` from rear floor hinge against a ceiling stop lip to block 100% of flying AND crawling predators while uncovering the floor chute), and **One-Way V-Funnel Baffle** for the catch box.
- **`calibration_spools_and_sleds.scad`** — Parametric 32 mm spool, 64 mm spool, and four rear-notched white PLA specimen towing sleds.

## Why Version 2 Flips UP Instead of Dropping Down
- In **Version 1**, a downward-opening floor trapdoor left the `44 x 26 mm` upper tunnel airway wide open, meaning a flying wasp or hornet could fly right over the hole into the beehive.
- In **Version 2**, pulling the bottom lever horn behind the rear floor hinge flips the `50 mm` flap **UP 31.3 degrees (`\`)** against a ceiling stop lip—sealing the entire tunnel floor-to-ceiling while deflecting flying hornets downward through the **One-Way V-Funnel** into the catch box. Gravity + the solenoid spring snap it back flat on the floor when power turns off.

## Slicer Settings
- **Filament:** White PLA 1.75 mm (matches the white tunnel floor so the overhead AI camera focuses on insect stripes and body shapes; print `diffuser_ring` in translucent/thin white PLA)
- **Layer height:** 0.20 mm
- **Infill:** 20%
- **Supports:** Touching buildplate only for `tunnel_body` (none needed for spools, sleds, lid, diffuser, gate, or V-funnel)

## Blind-Trial Sled Notch Key
Tactile notches on the rear edge identify specimens without dark ink labels that could bias the camera:
- **1 notch:** Western honeybee (*Apis mellifera*)
- **2 notches:** Western yellowjacket (*Vespula pensylvanica*)
- **3 notches:** European paper wasp (*Polistes dominula*)
- **4 notches:** Yellow-legged hornet (*Vespa velutina*)
