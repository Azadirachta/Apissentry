# ApisSentry

**Can an Arduino with an AI camera protect honeybees from local wasps and invasive hornets?**

A science fair engineering project by **Parth Rakshit** (Grade 7, Cope Middle School, Redlands Unified School District), entered in SIMSEF with the goal of advancing to the Thermo Fisher Scientific Junior Innovators Challenge (JIC).

## The idea

Western yellowjackets and European paper wasps attack Southern California beehives every summer and fall. Invasive yellow-legged hornets threaten to spread into California orchards. Orchards often lack Wi-Fi and wall power, so cloud cameras are impractical.

ApisSentry is a solar-powered beehive entrance tunnel. An Arduino Nicla Vision AI camera recognizes honeybees and three predator types. When it sees a predator, a trapdoor gate drops before the insect can enter. Inference runs on the chip, so there is no Wi-Fi delay.

## Engineering question and hypothesis

**Question:** Can a small, solar-powered Arduino camera tell a honeybee from three hive predators fast enough to close a trapdoor before they enter?

**Hypothesis:** If a small on-device FOMO model is trained on an Arduino Nicla Vision inside a tunnel lit by a steady LED ring, the gate will close on at least 90% of yellowjackets, paper wasps and hornets within 100 ms (60 ms stretch goal) and block fewer than 5 of 100 honeybees.

## System overview

- 3D-printed white PLA tunnel (44 mm x 26 mm interior), chimney mount holding the Nicla Vision 45 mm above the floor
- 5V white LED ring for even lighting
- Trapdoor flap driven by a 5V push-pull solenoid through a MOSFET driver with a flyback diode
- 1.5W 5V solar panel -> TP4056 charger/protection -> 18650 Li-ion cell (optional MT3608 boost to 5V)
- 4-class FOMO model (honeybee, yellowjacket, paper wasp, hornet) plus empty tunnel, trained in Edge Impulse on about 800 images

## Experiment

- 120 blind trials: 60 honeybee passes and 60 predator passes (20 each of yellowjacket, paper wasp, hornet), randomized
- Three speeds (0.2, 0.5, 1.0 m/s) and three light levels (dim, normal indoor, bright)
- Compared against a simple no-AI baseline rule
- Measures: catch rate per species, honeybee lockout rate, reaction time (ms), 3-day solar battery voltage log

## Repository layout

| Path | Contents |
| :--- | :--- |
| `docs/research-plan.md` | Form R research plan |
| `docs/hardware-and-wiring.md` | Wiring and assembly notes |
| `docs/test-track-guide.md` | Speed test track build and calibration |
| `docs/bill-of-materials.md` / `.csv` | Parts list |
| `docs/compliance-checklist.md` | SIMSEF/ISEF forms tracker (no personal data) |
| `cad/` | OpenSCAD spools and specimen sleds |
| `data/blind_trials_template.csv` | Log sheet for the 120 trials |
| `firmware/` | Arduino sketch and Edge Impulse library go here |

## Safety, Compliance & Privacy

- **Zero live stinging insects:** only dried, preserved invertebrate specimens and 1:1 scale models are used.
- **Low-voltage electronics:** 3.7V-5V DC, adult supervision during soldering and 3D printing, safety glasses, TP4056 battery protection.
- **Privacy:** signed SIMSEF/ISEF compliance PDFs containing personal contact details and signatures are intentionally excluded from this repository and tracked locally.

## License

MIT, see `LICENSE`.
