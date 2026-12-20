# CAD & 3D Printing Guide

**File:** `calibration_spools_and_sleds.scad` is a parametric OpenSCAD file with the 32 mm spool, 64 mm spool and four notched specimen sleds.

## Slicer settings
- Filament: white PLA 1.75 mm (matches the white tunnel floor so the camera focuses on insect silhouettes)
- Layer height: 0.20 mm
- Infill: 20%
- Supports: none (the top spool flange has a built-in 45 degree bevel)

## Exporting STLs
1. Open the file in OpenSCAD (openscad.org).
2. Set `part_to_render` to "all", "spool_32", "spool_64" or "sleds".
3. Press F6 to render, then File > Export > Export as STL.

## Blind-trial sled notch key
Tactile notches on the rear edge identify specimens without ink labels that could bias the camera:
- 1 notch: Western honeybee (*Apis mellifera*)
- 2 notches: Western yellowjacket (*Vespula pensylvanica*)
- 3 notches: Paper wasp (*Polistes* sp.)
- 4 notches: True hornet (*Vespa* sp.)
