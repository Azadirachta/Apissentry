# Benchtop Speed Test Track Build & Calibration Guide

Keep the tunnel level on a flat table and tow each specimen on a low-profile white PLA sled (10 x 15 x 1 mm) using clear 10 lb monofilament fishing line.

## Speed calibration (50 cm approach runway)
Place two strips of painter's tape exactly 0.50 m apart leading into the tunnel entrance and verify speed (v = d / t) with a phone stopwatch or slow-motion video.

| Target speed | Time across 50 cm | Real-world equivalent |
| :--- | :--- | :--- |
| 0.2 m/s | 2.50 s | Slow crawl / hovering inspection |
| 0.5 m/s | 1.00 s | Normal foraging approach |
| 1.0 m/s | 0.50 s | Fast darting hornet pass |

## Method 1: Motorized spool-winch track (recommended)
1. Print the four notched sleds from `cad/calibration_spools_and_sleds.scad` in white PLA. Glue one preserved specimen per sled. Fold spread wings inward if needed so they clear the 44 mm tunnel.
2. Print the 32 mm spool (~10 cm/rev) and 64 mm spool (~20 cm/rev) and press-fit onto a 3-6V DC TT gear motor shaft.
3. Tape the tunnel flat with a 50 cm runway, mount the TT motor 30 cm past the exit, and run 1 m of monofilament from the spool through the tunnel to an open U-shaped breakaway hook on the sled.
4. Pick voltage and spool per speed:
   - 0.2 m/s: 32 mm spool + 3V (2x AA), verify 2.50 s across 50 cm
   - 0.5 m/s: 32 mm spool + 6V (4x AA), verify 1.00 s
   - 1.0 m/s: 64 mm spool + 6V (4x AA), verify 0.50 s

## Method 2: Level gravity pulley rig (no extra electronics)
1. Tape a smooth roller (bobbin, LEGO wheel or straw) at the table edge 30 cm past the exit so the line bends down.
2. Tie a paper cup to the hanging end, with a cushion on the floor.
3. Tune counterweights with washers or coins (about 15-25 g for 0.2 m/s, 40-60 g for 0.5 m/s, 100-150 g for 1.0 m/s) until three timing runs match target times within +/-10%.
4. Use an open U-hook on the sled (with the 0.3 mm clear fishing line passing through the gate's 1.5 mm center thread V-notch) so that when the Flip-Up Diverter Gate pivots up to the ceiling, the sled hits the angled shield, unhooks cleanly, and slides down through the One-Way V-Funnel into the catch box.
