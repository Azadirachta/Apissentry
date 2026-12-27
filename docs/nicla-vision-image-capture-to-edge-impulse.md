# How to Capture Real Tunnel Photos on Arduino Nicla Vision & Add Them to Your Edge Impulse Dataset

Official step-by-step workflow for connecting your **Arduino Nicla Vision (`ABX00051`)** to your Windows PC, seeing a live camera preview, snapping real tunnel photos, and adding them directly into your existing **Edge Impulse** training database.

---

## Before You Plug In: Check Your Micro-USB Cable!
- The port on the **Arduino Nicla Vision** is **Micro-USB** (not USB-C).
- Make sure your Micro-USB cable is a **Data + Charge cable** (many cheap power-bank cables only have 2 power wires inside and won't show up on Windows!). When plugged in, Windows should make the USB "ding" sound.

---

## Step 1: Install Free OpenMV IDE (Has Official Nicla Vision Camera + Edge Impulse Uploader Built In!)
Arduino and Edge Impulse officially use **OpenMV IDE** for capturing live camera datasets on the Nicla Vision because it gives you a **live video screen** and a **1-click Edge Impulse uploader** with zero command-line setup:

1. Download and install **OpenMV IDE for Windows** from: https://openmv.io/pages/download
2. Open **OpenMV IDE** and plug your **Arduino Nicla Vision** into your PC's USB port.
3. Look at the **bottom-left corner** of OpenMV IDE and click the **Connect plug icon (`🔌`)**:
   - If a popup says *"New firmware available / Install latest OpenMV firmware on Arduino Nicla Vision?"* (or asks you to double-tap the tiny white **Reset button** on the Nicla Vision so its green LED fades in and out in bootloader mode), click **OK / Yes** and wait ~20 seconds for it to load the official camera firmware.
   - Once connected, the bottom-left icon turns into a green/red disconnect icon!

---

## Step 2: Aim Your Camera Inside the Lit White Tunnel (Live Video Check)
1. Mount or hold your **Arduino Nicla Vision** over the `45 mm` chimney opening of your white tunnel with your **`70 mm` Cool White LED Ring turned ON** (so the lighting matches real testing!).
2. Click the green **Play (`▶` Start)** button in the bottom-left corner of OpenMV IDE.
3. Look at the **top-right `Frame Buffer` window** in OpenMV IDE — you will see a **live video stream** straight from the Nicla Vision's camera!
   - Make sure the white tunnel floor fills the frame cleanly and the insect on its white sled is sharp and clear.
   - *(Tip: In the code editor on the left, changing `sensor.set_framesize(sensor.QVGA)` to `sensor.set_windowing((240, 240))` captures clean square frames that resize smoothly to FOMO's `96×96` input!)*

---

## Step 3: Snap Photos Using OpenMV's Built-In `Dataset Editor`
1. In the top menu bar of OpenMV IDE, click **`Tools` → `Dataset Editor` → `New Dataset`**.
2. Choose an empty folder on your computer to save your captured images (for example: `C:\Users\meht5600\.gemini\antigravity\scratch\apissentry\data\nicla_captures`).
3. OpenMV IDE automatically opens `dataset_capture_script.py`. Click the green **Play (`▶`)** button at the bottom-left so the live camera feed is running.
4. On the left sidebar (`Dataset Editor`), click **`New Class Folder`** (`📁+`) and create 5 folders:
   - `honeybee`
   - `yellowjacket`
   - `paper_wasp`
   - `hornet`
   - `empty_tunnel`
5. **Capture ~60–100 Photos per Folder:**
   - Click on the **`honeybee.class`** folder on the left to highlight it.
   - Place your preserved honeybee (on its white sled) inside the tunnel under the camera, and click **`Capture Data`** (camera icon on left toolbar, or press **`Ctrl + Shift + S`**) to snap a `.jpg` photo!
   - Slide and rotate the specimen slightly (`left`, `center`, `right`, `angled`, `entering`, `exiting`) between each click so every photo is slightly different!
   - Repeat for **`yellowjacket`**, **`paper_wasp`**, and **`hornet`**.
   - **Don't skip `empty_tunnel` (~100–150 frames):** Highlight `empty_tunnel.class` and snap photos of the **empty white tunnel** (including a few with just the empty white sled / clear fishing line, and under dim vs. bright room light) so your AI learns **not** to false-trigger when no bug is there!

---

## Step 4: Upload Your New Nicla Photos Into Your Existing Edge Impulse Project
You can send all your new photos into Edge Impulse in **either** of two super easy ways:

### Option A — Direct 1-Click Sync From OpenMV IDE
1. In OpenMV IDE's top menu, click **`Tools` → `Dataset Editor` → `Export` → `Log in to Edge Impulse Account and Upload to Project`**.
2. Enter your **Edge Impulse username and password**.
3. Select your **existing ApisSentry Edge Impulse project** from the dropdown list, keep **`Automatically split between training and testing (80/20)`** selected, and click **OK**!

### Option B — Drag-and-Drop Straight Into Your Edge Impulse Browser Tab
1. Open your project at https://studio.edgeimpulse.com and click **`Data acquisition`** on the left menu.
2. Click the **`Upload data`** button (top-right).
3. Select **`Choose Files`**, open your `nicla_captures\honeybee.class` folder, select all `.jpg` photos (`Ctrl + A`), keep **`Automatically split between training and testing`**, and click **`Upload data`**. Repeat for your other folders!

---

## Step 5: Draw Bounding Boxes (For FOMO Object Detection) & Retrain!
1. Inside Edge Impulse Studio, go to **`Data acquisition` → `Labeling queue`** (at the top).
2. **For Insect Photos (`honeybee`, `yellowjacket`, `paper_wasp`, `hornet`):**
   - Drag a tight box around the insect, type the exact matching label name you already used in your project (check spelling/capitalization so it merges into the exact same class instead of creating a duplicate class!), and click **`Save labels`**.
3. **For `empty_tunnel` Background Photos:**
   - **Do NOT draw any box!** Simply click **`Save labels`** (with `0` boxes) — this teaches FOMO that the empty white floor, sled, and shadows mean *"no insect present."*
4. Go to **`Impulse design` → `FOMO`** (or **`Retrain model`** on the left menu) and click **`Train model`**!
   - Edge Impulse will now train your model on **all your original images PLUS your real Nicla Vision tunnel photos**, dramatically boosting real-world tunnel accuracy!
5. Finally, go to **`Deployment`**:
   - Choose **`Arduino library`** (to download a `.zip` you add in **Arduino IDE** via `Sketch → Include Library → Add .ZIP Library...` to control `Pin D0` + your `IRF520` solenoid!) **or** **`OpenMV Firmware`** (to test live FOMO camera detection visually inside OpenMV IDE first!).
