# Hardware Assembly & Wiring Guide

## Key wiring connections
- **Solar input:** 5V 1.5W solar panel to IN+ / IN- (or USB-C input) on the TP4056 charger board.
- **Battery:** 18650 holder (B+ red, B- black) to B+ / B- on the TP4056.
- **5V rail:** TP4056 OUT+ / OUT- to IN+ / IN- on the optional MT3608 boost converter (solder to the input pads, not the USB port). **Adjust the MT3608 potentiometer to 5.0V with a multimeter before connecting the Nicla Vision, LED ring or MOSFET driver.**
- **Tunnel lighting:** Adafruit Cool White LED Ring (5138), plain 2-wire, + and - directly to the 5V and GND rails (no data pin or NeoPixel code).
- **Solenoid driver and flyback protection:**
  - Nicla Vision digital pin D0 (signal wire) to the MOSFET driver SIG input, with a common GND.
  - Keep `nicla::enable3V3LDO();` in firmware so D0 switches reliably at 3.3V.
  - With an IRF520 module, solder a 1N4007 flyback diode across the solenoid leads (silver stripe toward +5V).
- **Camera mounting:** Nicla Vision face-down over the chimney viewing hole with M2 screws, lens looking straight down at the white floor (45 mm focal distance).
- **Flip-Up Diverter Gate Linkage (v2):** 2 mm 304 stainless rod cut to 54 mm for the rear floor hinge pin, plus a short linkage wire connecting the 5V solenoid plunger to the downward lever tab beneath the rear hinge. Pulling the bottom tab backward flips the 50 x 38 mm gate **UP 31° against the ceiling stop lip** (sealing the hive doorway against flying pests and deflecting them downward through the One-Way V-Funnel); gravity + the solenoid's return spring snap it flat on the floor when OFF.
