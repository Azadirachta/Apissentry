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
- **Trapdoor linkage:** 2 mm 304 stainless rod cut to 54 mm for the hinge pin, plus a short Z-bent linkage between the solenoid plunger and the trapdoor actuator arm.
