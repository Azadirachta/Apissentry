# ApisSentry - Research Plan (SIMSEF Form R)

**Project Title:** ApisSentry: Can an Arduino with an AI Camera Protect Honeybees from Local Wasps and Invasive Hornets?

**Student Researcher:** Parth Rakshit (Grade 7, Junior Division)
**School:** Cope Middle School, Redlands Unified School District
**Adult Sponsor:** Angela Vasquez (Science Teacher / Advisor, Cope Middle School)
**Direct Supervisor:** Shitij Mehta (Parent / Guardian, home engineering workspace)

## Summary
Local predators like Western yellowjackets and invasive European paper wasps already attack Southern California beehives, while invasive yellow-legged hornets threaten to spread into California orchards. ApisSentry is a solar-powered entrance tunnel for beehives that uses an Arduino Nicla Vision AI camera to recognize multiple wasp and hornet predators and drop a fast trapdoor gate before they can enter. The goal is for the gate to close on at least 90% of predators in under 100 ms (60 ms stretch goal) and let almost all honeybees through (< 5% lockout). The on-device model is trained in Edge Impulse on ~800 images and evaluated across 120 blind runs at three speeds and three brightness levels, compared against a simple no-AI baseline rule.

## Purpose / Rationale
Honeybees pollinate about one out of every three bites of food we eat, so losing beehives hurts local farmers and our food supply. In Southern California, native Western yellowjackets (*Vespula pensylvanica*) and invasive European paper wasps (*Polistes dominula*) attack beehives every summer and fall, while agricultural inspectors work to keep invasive yellow-legged hornets (*Vespa velutina*) from spreading into California orchards. Orchards often lack Wi-Fi or wall power, making cloud cameras impractical. Building on prior research such as VespAI, this project investigates whether a low-cost, standalone solar AI camera tunnel can protect a hive from multiple local and invasive predators in real time.

## Engineering Question & Hypothesis
**Engineering Question:** Can a small, solar-powered Arduino camera tell the difference between a honeybee and three hive predators (Western yellowjackets, European paper wasps, and yellow-legged hornets) fast enough to close a trapdoor gate before they enter the hive?

**Hypothesis:** If a small on-device AI model (FOMO) is trained on an Arduino Nicla Vision inside a tunnel lit by a steady LED ring, then the gate will close on at least 90% of yellowjackets, paper wasps, and hornets within 100 ms (60 ms stretch goal) and block fewer than 5 out of 100 honeybees, because inference runs directly on the chip without Wi-Fi delay.

## Procedure
1. **Build the tunnel (v2 Flip-Up Diverter):** Design and 3D-print a white PLA entrance tunnel (200 mm long; 44 mm x 26 mm interior) with an overhead chimney mount placing the Nicla Vision 45 mm above the floor, a 5V white LED ring for even illumination, and an 80 mm runway leading to a rear-hinged **Flip-Up Diverter Gate (50 x 38 mm)** linked to a 5V push-pull solenoid that flips the gate UP 31° against a ceiling stop lip (blocking flying pests and deflecting them down through a One-Way V-Funnel into the catch box).
2. **Wire electronics and solar power:** Connect the Nicla Vision to a MOSFET driver module (with flyback diode) to drive the solenoid. Wire a 1.5W 5V solar panel through a TP4056 charger/protection board to a rechargeable 3.7V 18650 battery (plus optional MT3608 5V boost converter).
3. **Collect training dataset (~800 images):** Record short video passes while sliding preserved specimens through the tunnel: ~200 honeybee, ~150 Western yellowjacket, ~150 paper wasp, ~150 hornet, ~150 empty tunnel.
4. **Train 4-class FOMO model:** Upload and label images in Edge Impulse, train a FOMO object-detection model, deploy the compiled Arduino C++ library to the Nicla Vision.
5. **Run 120 blind trials:** 60 honeybee passes and 60 predator passes (20 yellowjackets, 20 paper wasps, 20 hornets) in randomized order on a calibrated motorized track at three speeds (0.2, 0.5, 1.0 m/s) and three ambient light levels, alongside a no-AI baseline rule.
6. **Measure latency and solar endurance:** Measure reaction time in ms from predator entry to ceiling-sealing gate flip, and log battery voltage over 3 days to verify solar charging.

## Variables & Controls
- **Independent:** insect species (4 classes), transit speed (0.2, 0.5, 1.0 m/s), ambient brightness (dim, normal indoor, bright)
- **Dependent:** gate action (correct catch vs. error), reaction time (ms), battery voltage (V)
- **Controls:** camera height (45 mm), LED ring brightness, AI confidence threshold (80%), empty-tunnel control passes

## Safety & Disposal
- No live stinging insects: only dried, preserved specimens and 1:1 scale models.
- Safety glasses and closed-toe shoes during fabrication; direct adult supervision during soldering, hot gluing and 3D printing.
- Low-voltage (3.7V-5V) components only, TP4056 protection board, battery switched OFF while wiring, fingers clear of the trapdoor.
- Disposal: no chemicals or biohazards; specimens stay sealed in display containers; PLA scraps recycled; worn Li-ion cells go to e-waste recycling.

## Data Analysis Plan
- Per-species confusion matrix: catch rate per predator class and lockout rate for honeybees across all 120 trials.
- Latency: mean and standard deviation of reaction time (ms) at 0.2, 0.5 and 1.0 m/s.
- Charts: accuracy by species, speed and light; line graph of 3-day solar battery voltage.

## Bibliography
- O'Shea-Wheller, T. A., et al. (2024). VespAI: A deep learning-based system for the detection of invasive hornets. *Communications Biology, 7*, 396.
- Monceau, K., Bonnard, O., & Thiery, D. (2014). Vespa velutina: A new invasive predator of honeybees in Europe. *Journal of Pest Science, 87*(1), 1-16.
- UC Agriculture and Natural Resources (UC IPM). (2024). Yellowjackets and Other Social Wasps: Pest Notes for Home and Landscape. https://ipm.ucanr.edu/
- Arduino Documentation. (2025). Getting Started with Arduino Nicla Vision and Object Detection. https://docs.arduino.cc/hardware/nicla-vision/
- Edge Impulse Documentation. (2025). Object Detection with FOMO. https://docs.edgeimpulse.com/
