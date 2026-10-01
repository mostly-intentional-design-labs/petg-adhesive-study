# Additive manufacturing parameters for the PETG torsional screening specimens

The test parts were produced on an Original Prusa i3 MK3 using the default Prusa PETG profile. The values below reproduce the recorded settings originally presented as Table 1 of the working manuscript. The bonding face was printed directly on the build plate and corresponds to the first-layer surface.

The photographed filament spool is labeled **OVERTURE PETG Rock White, 1.75 mm, lot 16033**. The photographed desktop shortcut displays **PrusaSlicer 2.9.6**. The researcher confirmed that this version was used to prepare the specimen prints. See the [filament label](../media/photos/petg-filament-lot.jpeg) and [PrusaSlicer shortcut](../media/photos/prusaslicer-version.jpeg).

| Parameter | Recorded value |
|---|---|
| Nozzle diameter | 0.4 mm |
| Nozzle temperature | 250 °C |
| Build plate temperature | 80 °C |
| Build surface | Original Prusa PEI surface |
| Build-plate adhesive | None |
| Build-plate cleaning | 99 % isopropyl alcohol before each print |
| Layer height | 0.15 mm |
| Infill | 15 % |
| Infill pattern | Cubic |
| Perimeters | 4 |
| Top solid layers | 6 |
| Bottom solid layers | 6 |

## Published Prusa defaults: reference, not an experimental record

PrusaSlicer uses separate **printer**, **print**, and **filament** presets. The table below combines Prusa Research's `Original Prusa i3 MK3` (0.4 mm nozzle), its default print preset `0.15mm QUALITY @MK3`, and the distinct filament preset `Prusa PETG`. The values were resolved through the presets' inheritance chains in the official **PrusaResearch 2.5.0** configuration bundle, the first bundle in the index's PrusaSlicer 2.9.6 compatibility group. The listed values were also checked in bundles 2.4.16 and 2.5.9 and did not change across those three snapshots. **This does not establish which bundle, print preset, or overrides generated the test specimens.** PrusaSlicer can update system presets independently of the application version, and a saved project can carry custom settings.

| Setting | Published Prusa reference | Recorded for these specimens |
|---|---|---|
| Nozzle diameter | 0.4 mm | 0.4 mm |
| Filament nozzle temperature, first / later layers | 240 / 240 °C | 250 °C; layer distinction not recorded |
| Bed temperature, first / later layers | 85 / 90 °C | 80 °C; layer distinction not recorded |
| Layer height, first / later layers | 0.20 / 0.15 mm | 0.15 mm nominal; first layer not recorded |
| Infill density and pattern | 15 %, gyroid | 15 %, cubic |
| Perimeters | 2 | 4 |
| Top / bottom solid layers | 6 / 5 | 6 / 6 |
| First-layer / external-perimeter / perimeter speed | 20 / 25 / 45 mm/s | Not recorded |
| Infill / solid-infill / top-solid-infill / bridge speed | 80 / 80 / 40 / 25 mm/s | Not recorded |
| Travel speed | 180 mm/s | Not recorded |
| Extrusion width, first layer / most features / top solid infill | 0.42 / 0.45 / 0.40 mm | Not recorded |
| Part-cooling fan, minimum / maximum / bridges | 30 / 50 / 50 % | Not recorded |
| Cooling transition | Fan disabled for first 3 layers; full fan from layer 5; fan threshold 20 s/layer; print slowdown below 15 s/layer | Not recorded |
| Filament maximum volumetric speed | 8 mm³/s | Not recorded |

The speeds are **preset limits or targets**, not measured toolpath speeds; small layers, geometry, and the volumetric-flow limit can reduce actual speed. The default extrusion widths are nominal slicer settings, not measured bead widths. The recorded 250 °C nozzle, 80 °C bed, cubic infill, four perimeters, and six bottom layers do **not** match this published preset combination. They take precedence as the experimental record; the mismatch cannot be resolved by assuming an unrecorded profile or override. `Prusa PETG` and `Generic PETG` are separate filament preset names, although both inherit the same `*PET*` thermal and cooling values for this MK3 snapshot.

To identify the actual print, inspect an original 3MF project, exported configuration bundle, or specimen G-code header/footer for the printer, print and filament preset names, `config_version`, and overrides. Until then, the exact preset revision and the actual speed, extrusion-width and cooling settings remain unverified.

### Sources

- [Prusa Research, official PrusaResearch 2.5.0 configuration bundle](https://raw.githubusercontent.com/prusa3d/PrusaSlicer-settings-prusa-fff/main/PrusaResearch/2.5.0.ini), sections `[filament:Prusa PETG]`, `[filament:*PET*]`, `[print:0.15mm QUALITY @MK3]`, `[print:*0.15mm*]`, `[print:*common*]`, and `[printer:Original Prusa i3 MK3]`. Retrieved 2026-10-01; SHA-256 `61e1f4f950a1363eb0472f30c1c988979b1e8ba1599a2667b7c1d96188669cac`.
- [Prusa Research, configuration index](https://github.com/prusa3d/PrusaSlicer-settings-prusa-fff/blob/main/PrusaResearch/index.idx), which places bundle 2.5.0 in the PrusaSlicer 2.9.6 compatibility group.
- [Prusa Research, bundles 2.4.16](https://raw.githubusercontent.com/prusa3d/PrusaSlicer-settings-prusa-fff/main/PrusaResearch/2.4.16.ini) and [2.5.9](https://raw.githubusercontent.com/prusa3d/PrusaSlicer-settings-prusa-fff/main/PrusaResearch/2.5.9.ini), used to check stability of the listed MK3 and PETG values across published snapshots.
- [Prusa Knowledge Base, PrusaSlicer general information](https://help.prusa3d.com/article/prusaslicer-general-info_1910), explaining the separate print, filament and printer settings.
- [Prusa community forum, system-preset inheritance and updates](https://forum.prusa3d.com/forum/prusaslicer/updates-to-custom-printer-print-and-filament-profiles/), corroborating why a PrusaSlicer application version alone does not identify a unique preset revision.
- [r/prusa3d discussion of PETG preset names](https://www.reddit.com/r/prusa3d/comments/gjyi1v/), distinguishing `Prusa PETG` from `Prusament PETG`; community reports are used only to interpret naming, not as a source of numerical defaults.
