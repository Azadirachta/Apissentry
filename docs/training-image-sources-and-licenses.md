# ApisSentry — Verified Training Image Sources & Usage / License Policies

Complete guide to legally downloading **top-down (dorsal)** training images for all **4 exact target insect classes** in **ApisSentry (`SIMSEF JR-ROBO-094`)**, along with exact license rules and SIMSEF/ISEF citation requirements.

---

## 1. Exact Scientific Names & Taxon IDs to Search

Always search using the **scientific name** so you never mix in unrelated look-alike species (like bumblebees or hoverflies):

| Class Label in Edge Impulse | Common Name | Scientific Name | Role in ApisSentry |
| :--- | :--- | :--- | :--- |
| `honeybee` | Western Honeybee | ***Apis mellifera*** | **Safe Pollinator** (Gate stays FLAT `0°`) |
| `yellowjacket` | Western Yellowjacket | ***Vespula pensylvanica*** | **Local CA Predator #1** (Gate flips UP `31.3°`) |
| `paper_wasp` | European Paper Wasp | ***Polistes dominula*** *(+ Polistes sp.)* | **Local CA Predator #2** (Gate flips UP `31.3°`) |
| `hornet` | Yellow-Legged / Asian Hornet | ***Vespa velutina*** *(+ Vespa sp.)* | **Invasive Predator #3** (Gate flips UP `31.3°`) |

*(Tip: Because ApisSentry's Nicla Vision camera looks **straight down** from `45 mm` above a white floor, prioritize **top-down / dorsal** photos showing the back of the thorax, abdomen stripes, and wings rather than side-view flower macro shots!)*

---

## 2. All Verified Download Sources & Usage Policies

| # | Source & Direct Download Links | Which of Your 4 Species It Has | Exact License | Science-Fair Usage Policy (What Is Allowed & Required) |
| :- | :--- | :--- | :---: | :--- |
| **1** | **Zenodo — Insect Detect (Detection Dataset)**<br>https://zenodo.org/records/7725940<br>*(DOI: `10.5281/zenodo.7725940`)* | ***Apis mellifera*** (`hbee`) + **Social Wasps** (`wasp`: *Vespula* / *Polistes*) — **top-down camera view on white background!** | **`CC BY 4.0`** | **Best match for our white tunnel!** Free to download, crop, train AI models, push to GitHub, and show on SIMSEF slides. **Requirement:** Credit *Sittinger, M. (2023), Zenodo, DOI: 10.5281/zenodo.7725940 (CC BY 4.0)*. |
| **2** | **Zenodo — Insect Detect (Classification Dataset v2)**<br>https://zenodo.org/records/8325384<br>*(DOI: `10.5281/zenodo.8325384`)* | Cropped top-down ***Apis mellifera*** (`bee_apis`) + **Wasps** | **`CC BY-NC-SA 4.0`** | **100% allowed for non-commercial student science-fair research & ML training.** Cannot be sold commercially; credit *Sittinger, M. (2023), Zenodo (CC BY-NC-SA 4.0)* and keep any shared derivative dataset non-commercial. |
| **3** | **Kaggle — The BeeImage Dataset (Annotated Honey Bees)**<br>https://www.kaggle.com/datasets/jenny18/honey-bee-annotated-images | Thousands of overhead hive-entrance photos of ***Apis mellifera*** | **`CC0 1.0`** *(Public Domain)* | **Zero restrictions!** Completely free for AI training, cropping, GitHub, and SIMSEF slides without copyright limits (still cite in Bibliography as good scientific practice). |
| **4** | **iNaturalist (Pre-Filtered to Open Licenses Only!)**<br>• *Apis mellifera*: [Open-License Link](https://www.inaturalist.org/observations?taxon_id=47219&quality_grade=research&photo_license=cc0,cc-by,cc-by-nc)<br>• *Vespula pensylvanica*: [Open-License Link](https://www.inaturalist.org/observations?taxon_id=61355&quality_grade=research&photo_license=cc0,cc-by,cc-by-nc)<br>• *Polistes dominula*: [Open-License Link](https://www.inaturalist.org/observations?taxon_id=84640&quality_grade=research&photo_license=cc0,cc-by,cc-by-nc)<br>• *Vespa velutina*: [Open-License Link](https://www.inaturalist.org/observations?taxon_id=119019&quality_grade=research&photo_license=cc0,cc-by,cc-by-nc) | **All 4 exact species!** (`Research-Grade` community-verified IDs, including California *Vespula pensylvanica* & *Polistes dominula*!) | **`CC0` / `CC BY` / `CC BY-NC`** *(via URL filter)* | **CRITICAL RULE:** Default iNaturalist photos are *"All Rights Reserved"* unless filtered! Always use the **`photo_license=cc0,cc-by,cc-by-nc`** links on the left so **100% of results allow non-commercial student ML training**. Log observer usernames/URLs in your dataset log (or export via GBIF below for 1-line DOI credit!). |
| **5** | **GBIF (Global Biodiversity Information Facility)**<br>https://www.gbif.org/occurrence/gallery | **All 4 exact species!** (Pulls open-licensed museum & iNaturalist research photos) | **`CC0 1.0` / `CC BY 4.0` / `CC BY-NC 4.0`** | Filter by Scientific Name + **License (`CC0` or `CC BY 4.0`)**. When you download a GBIF ZIP, GBIF generates **one official DOI** that legally credits every single photographer in one Bibliography line! |
| **6** | **Roboflow Universe (Pre-Boxed Object Detection Sets)**<br>• *Vespa velutina*: https://universe.roboflow.com/search?q=vespa+velutina<br>• *Polistes* Paper Wasps: https://universe.roboflow.com/search?q=polistes+wasp<br>• *Apis mellifera* / Yellowjackets: https://universe.roboflow.com/search?q=apis+mellifera | Pre-labeled bounding-box sets for ***Vespa velutina***, ***Polistes***, ***Vespula***, and ***Apis mellifera*** | **`CC BY 4.0`** *(check badge on each project)* | Exports directly in **Edge Impulse / COCO / Pascal VOC** bounding-box format! Only download projects showing the **`CC BY 4.0`** or **`Public Domain`** license badge on their Overview tab, and cite the project author + URL. |
| **7** | **VespAI Academic Repository (*Communications Biology*)**<br>https://github.com/andrw3000/vespai | Top-down bait-station validation examples of ***Vespa velutina***, ***Apis mellifera***, and wasps | **`CC BY-NC-SA 4.0`** | Free for non-commercial student research & educational reference with citation to *O'Shea-Wheller et al. (2024), Communications Biology 7, 396* (full raw archive available upon author request). |
| **8** | **USDA ARS Image Gallery & Wikimedia Commons**<br>• USDA ARS: https://www.ars.usda.gov/oc/images/image-gallery/<br>• Commons *Apis mellifera*: https://commons.wikimedia.org/wiki/Category:Apis_mellifera<br>• Commons *Vespula pensylvanica*: https://commons.wikimedia.org/wiki/Category:Vespula_pensylvanica<br>• Commons *Polistes dominula*: https://commons.wikimedia.org/wiki/Category:Polistes_dominula<br>• Commons *Vespa velutina*: https://commons.wikimedia.org/wiki/Category:Vespa_velutina | Clean, high-resolution dorsal reference photos of **all 4 exact species** | **USDA = U.S. Public Domain**<br>Commons = **`CC0` / `CC BY` / `CC BY-SA`** | **USDA ARS photos are copyright-free U.S. Public Domain** (great for slides/quad charts too — credit *"Photo courtesy of USDA Agricultural Research Service"* and don't imply government endorsement). On Wikimedia Commons, copy the 1-line `CC` credit shown under each image. |

---

## 3. Three Golden Rules for SIMSEF / ISEF Judges & Edge Impulse Training

1. **Never Use Random Google Images ("All Rights Reserved"):** Only download from the open-licensed links above (`CC0`, `CC BY 4.0`, `CC BY-NC 4.0`, `CC BY-NC-SA 4.0`, or `USDA Public Domain`). Since your Grade 7 science-fair project is **100% non-commercial educational research**, both `CC BY` and `CC BY-NC` licenses are completely valid!
2. **Training Data Credit vs. Slide Display Credit:**
   - For **training images inside Edge Impulse**, list every dataset name, author, license, and DOI/URL in your **Project Notebook & Bibliography**.
   - For **any single photo pasted visibly onto a PowerPoint slide or Quad Chart**, SIMSEF/ISEF rules require a tiny credit line **directly underneath that photo** (best of all: display photos taken **by Parth's own Arduino Nicla Vision camera** inside the tunnel and label them *"Photo taken by Student Researcher"*!).
3. **Stick to Your ~800-Image Hybrid Formula (Top-Down Views Only!):**
   - **`~400` Public Top-Down Images** (`~100` *Apis mellifera*, `~100` *Vespula pensylvanica*, `~100` *Polistes dominula*, `~100` *Vespa velutina*) downloaded from the sources above.
   - **`~400` Real Tunnel Frames** captured directly by your **Arduino Nicla Vision** looking straight down inside your white LED-lit tunnel (`~250` frames sliding your preserved specimens at different angles/positions + **`~150` empty white-tunnel frames** so shadows or fishing line never trigger a false alarm!).
