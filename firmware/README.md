# ApisSentry Firmware (Arduino Nicla Vision)

Place the compiled Edge Impulse Arduino library (.zip) and the main `ApisSentry.ino` sketch in this folder.

## Pinout and runtime settings
- **Board:** Arduino Nicla Vision (STM32H747)
- **Solenoid trigger:** digital pin D0 to MOSFET driver SIG input
- **3.3V logic rail:** call `nicla::enable3V3LDO();` in `setup()` so D0 reliably drives the MOSFET
- **Confidence threshold:** 0.80 for predator classes (yellowjacket, paper_wasp, hornet)
- **Safe pass class:** honeybee (trapdoor stays open)
- **Lighting:** plain 2-wire 5V Adafruit Cool White LED Ring (5138), always on during trials
