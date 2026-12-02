bill of materials — as built

What is **on this machine right now**. Spares and the wider parts pile are tracked
outside this repo.

Source column: `Stock` = shipped with the printer | `ordered` = bought in | `local` = local shop.

electronics

| Part | Source | Notes |
|---|---|---|
| Mainboard V4.2.7 | Stock | STM32F103/GD32F303, TMC2225, **fitted** |
| PSU Fat 350 W | Stock | CMS-350-24, 24 V, 215×145×60 |
| Endstop switches X/Y/Z | Stock | mechanical, 3-pin |
| Wiring loom | Stock | motors, endstops, fans, thermistors |
| Micro USB-A to Micro-B cable, 100 cm | ordered | board ↔ knave |

Not fitted, on hand: V3 SE heatbreak and V3 SE thermistor (spares, off the fitted hotend), Mainboard V4.2.2 (**dead, burnt**), PSU Slim 350 W (LRS-350-24), DWIN 480×320 LCD ×2, Arduino Mega 2560 + RAMPS 1.4 + DRV8825
(a whole alternative controller stack), Raspberry Pi Zero 2 W (**retired**),
3D Touch sensor (blocked on a duct mount), Filament Break Detection
Kit + cable, XL6009 step-up converter.

toolhead

| Part | Source | Notes |
|---|---|---|
| Hotend, Ender-3 V3 SE | | **fitted** — block, heatsink, heater, nozzle. Vendor ceiling 260 °C. Values and open checks in [`hotend.md`](hotend.md) |
| Heatbreak, stock Ender 3 | Stock | **fitted** in the V3 SE hotend. MK8 type, PTFE-lined through to the nozzle |
| Hotend V3 | ordered | all-metal high flow, **off the machine**, no throat tube. Carries the 0.8 mm hardened steel nozzle from its package. Sold under a "High Temp High Flow Pro" name |
| Hotend accessory kit | ordered | |
| Throat tube 2.0 | ordered | |
| Throat tube, replacement | see above | all-metal heatbreak with a cold-side PTFE feeder, for the V3 hotend. **Failed, off the machine** |
| Nozzle 0.4 mm | Stock / ordered | MK8 compatible, M6. Fits the V3 hotend; the V3 SE nozzle is listed as M6, 16.8 mm, unverified against these |
| Heater cartridge 24 V 40 W | Stock | ~14.4 Ω |
| Hotend thermistor | Stock | **fitted**, stock sensor — EPCOS curve confirmed 2026-08-08 |
| 5015 blower (part cooling) | ordered / ordered | in the Satsana duct |
| 4010 axial (heatsink) | ordered / ordered | always-on 24 V |
| Extruder (stock MK8 style) | Stock | relocated to the gantry — **direct drive** |
| Extrusion mechanism kit | ordered | |

Out of the filament path now that it is direct drive: bowden tube, PC4-M6 and
PC4-M10 fittings.

motion

| Part | Source | Notes |
|---|---|---|
| Stepper motor 42-34 ×4 | Stock | NEMA17 1.8°, X, Y, Z, E |
| Dual screw rod upgrade kit | ordered | **second Z**, both motors on one driver |
| GT2 belts X 765 mm / Y 720 mm | Stock | 6 mm closed loop |
| GT2 pulley 20T ×4 | Stock | 5 mm bore — sets `rotation_distance: 40` |
| Z leadscrew T8×2 | Stock | sets Z `rotation_distance: 8` |
| Z anti-backlash nut, coupler | Stock | |
| V-slot POM wheels ×13 | Stock | with 625ZZ |

The dual Z kit is the reason `z_tilt` is impossible and gantry rack is a manual,
power-off job.

frame and bed

| Part | Source | Notes |
|---|---|---|
| 4040 / 2040 / 2020 extrusions | Stock | standard Ender 3 frame |
| Heated bed 235×235 | Stock | alu + PCB heater |
| Bed thermistor | Stock | NTC 100 kΩ, Beta 3950 |
| Build surface | ordered | PEI sheet + magnetic base, 220×220 — **note: smaller than the 235×235 bed** |
| Carborundum glass plate | Stock | 235×235×4, alternative surface |
| Bed springs / levelling knobs | Stock | |

The 220 × 220 PEI sheet on a 235 × 235 bed means usable area is smaller than
`position_max` claims. Worth confirming against the bed mesh bounds.

printed parts

Direct drive bracket, Satsana 5015 duct, dual-Z hardware — all in
[`printed-parts.md`](printed-parts.md), which is also where the source models get
recorded.

