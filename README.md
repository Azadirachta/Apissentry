# ApisSentry

**Can an Arduino with an AI camera protect honeybees from local wasps and invasive hornets?**

A science fair engineering project by **Parth Rakshit** (Grade 7, Cope Middle School, Redlands Unified School District), entered in SIMSEF with the goal of advancing to the Thermo Fisher Scientific Junior Innovators Challenge (JIC).

## The idea

Western yellowjackets and European paper wasps attack Southern California beehives every summer and fall. Invasive yellow-legged hornets threaten to spread into California orchards. Orchards often lack Wi-Fi and wall power, so cloud cameras are impractical.

ApisSentry is a solar-powered beehive entrance tunnel. An Arduino Nicla Vision AI camera recognizes honeybees and three predator types. When it sees a predator, a **flip-up diverter gate** pivots upward 31° against the tunnel ceiling—sealing 100% of the hive doorway against flying wasps/hornets and deflecting them downward through a one-way V-funnel into an under-porch catch box. Inference runs on the chip, so there is no Wi-Fi delay.

![ApisSentry 3D Assembly](docs/images/apissentry-assembly-diagram.png)

## Engineering question and hypothesis

**Question:** Can a small, solar-powered Arduino camera tell a honeybee from three hive predators fast enough to flip a ceiling-sealing diverter gate before they fly inside?

**Hypothesis:** If a small on-device FOMO model is trained on an Arduino Nicla Vision inside a tunnel lit by a steady LED ring, the gate will flip UP to seal the ceiling on at least 90% of yellowjackets, paper wasps and hornets within 100 ms (60 ms stretch goal) and block fewer than 5 of 100 honeybees.

## System overview (Version 2 — Flip-Up Ceiling-Sealing Diverter)

- 3D-printed white PLA tunnel (200 mm x 50 mm x 32 mm outer; 44 mm x 26 mm interior), chimney mount holding the Nicla Vision 45 mm above the floor, and an 80 mm reaction runway before the gate
- 5V white LED ring for even, shadow-free lighting
- Rear-hinged **Flip-Up Diverter Gate (50 x 38 mm)** pulled UP 31° to a ceiling stop lip by a 5V push-pull solenoid (through an IRF520 MOSFET driver with a 1N4007 flyback diode), plus a **One-Way V-Funnel** in the ventilated catch box
- 1.5W 5V solar panel -> TP4056 charger/protection -> 18650 Li-ion cell -> MT3608 5.0V boost inside the Side Electronics Box
- 4-class FOMO model (honeybee, yellowjacket, paper wasp, hornet) plus empty tunnel, trained in Edge Impulse on ~800 hybrid images

## Experiment

- 120 blind trials: 60 honeybee passes and 60 predator passes (20 each of yellowjacket, paper wasp, hornet), randomized
- Three speeds (0.2, 0.5, 1.0 m/s) and three light levels (dim, normal indoor, bright)
- Compared against a simple no-AI baseline rule
- Measures: catch rate per species, honeybee lockout rate, reaction time (ms), 3-day solar battery voltage log

## Repository layout

| Path | Contents |
| :--- | :--- |
| `docs/research-plan.md` | Form R research plan |
| `docs/bill-of-materials.md` / `.csv` | Complete 30-item master parts list (every electronic, mechanical, fastener & test-track item) |
| `docs/dimensional-specifications.md` | Full engineering dimensional spec sheet + blueprint (`docs/images/apissentry-dimensional-blueprint.png`) |
| `docs/step-by-step-assembly-guide.md` | Step-by-step 3D-print, mechanical assembly, wiring, `5.0V` pre-tuning & calibration guide |
| `docs/solder-free-wiring-guide.md` | 100% Solder-Free build option using WAGO `221-415` lever hubs, `18650 Battery Shield V3` & clips |
| `docs/training-image-sources-and-licenses.md` | Verified open-license AI training image datasets & SIMSEF/ISEF usage policies for all 4 species |
| `docs/nicla-vision-image-capture-to-edge-impulse.md` | Step-by-step guide to connect Arduino Nicla Vision, snap real tunnel photos & upload to Edge Impulse |
| `docs/hardware-and-wiring.md` | Wiring notes and pinout summary |
| `docs/test-track-guide.md` | Speed test track build and calibration |
| `docs/compliance-checklist.md` | SIMSEF/ISEF forms tracker (no personal data) |
| `cad/stl/` & `cad/` | 9 ready-to-slice watertight `.STL` files + parametric OpenSCAD source (`apissentry_tunnel_v2.scad`) |
| `presentation/` | Finalized SIMSEF presentation slides and Quad Chart (`JR-ROBO-094`) |
| `data/blind_trials_template.csv` | Log sheet for the 120 trials |
| `firmware/` | Arduino sketch and Edge Impulse library go here |

## Safety, Compliance & Privacy

- **Zero live stinging insects:** only dried, preserved invertebrate specimens and 1:1 scale models are used.
- **Low-voltage electronics:** 3.7V-5V DC, adult supervision during soldering and 3D printing, safety glasses, TP4056 battery protection.
- **Privacy:** signed SIMSEF/ISEF compliance PDFs containing personal contact details and signatures are intentionally excluded from this repository and tracked locally.

## License

MIT, see `LICENSE`.
