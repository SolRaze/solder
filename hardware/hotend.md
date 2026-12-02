hotend

![toolhead, six sides](model/toolhead.png)
toolhead sheet shows the spider v3 | placed by rule, not measured, see [`model.md`](model.md)

spider v3 hotend | all-metal | fitted | recorded 2026-11-18 | 0.8 hardened steel nozzle

pins [`electronics.md`](electronics.md) | procedures [`calibration.md`](../setup/calibration.md) | sources [`references.md`](../references.md)

what it is
spider v3 heater block, heatsink, throat | all-metal | no PTFE in the melt zone
heater e3d cartridge | voltage unconfirmed, evidence points to 12 V on the 24 V board | `max_power: 0.25` stopgap
evidence | 200 °C in about 90 s at 25 % duty
fix | 24 V 40 W 6×20 mm cartridge | then `max_power` back to 0.7–1.0 and retune pid
thermistor B3950 100K NTC glass bead | 3×25 mm | XH2.54 | 1 m lead | SKU R192607 | klipper `Generic 3950`
heater on `PA1` | sensor on `PC5` | heatsink fan on the always-on 24 V header, load-bearing
satsana duct below the block | outlet angled at the nozzle tip | not touching | confirmed 2026-11-29
heater load at 240 °C, `max_power` 0.25 | fan off, extruding 6–14 mm³/s: 0.17–0.18 | printing, fan on: 0.22–0.235 | `flow-test.sh` measures it

live config

| Key | Live `printer.cfg` | State |
|---|---|---|
| `sensor_type` | Generic 3950 | check the room-temperature reading, within ~3 °C of the bed when both are cold |
| `max_power` | 0.25 | stopgap, 12 V 30–40 W cartridge near its rating; never raise until 24 V is fitted or confirmed, not even for `PID_CALIBRATE` |
| `max_temp` | 285 | all-metal ceiling; drop to the thermistor's rating if R192607 is rated lower |
| pid | 4.622 / 0.207 / 25.826, `SAVE_CONFIG` block | tuned at 200 °C, `max_power` 0.25, part fan off; valid only at 0.25, redo with a 24 V cartridge |
| `[verify_heater extruder]` | `max_error: 90`, `check_gain_time: 20`, `heating_gain: 2` | never widen it to pass a tune |

unverified — check on the machine
- TODO cartridge voltage | read the sleeve etching | or the order listing | or heat test: `max_power` 0.15, heat to 100 °C, time it
  0.15 duty delivers 0.6× rating on a 12 V cartridge, 0.15× on a 24 V one | quick climb = 12 V | slow or stalls short of 100 = 24 V
  meter, when one is on hand | 24 V 40 W reads about 14.4 Ω | 12 V reads about 3.6–4.8 Ω
- thermistor maximum rating against `max_temp` 285
- nozzle height against the old hotend | re-run the z endstop step in `calibration.md` before the first print

spare — ender-3 v3 se hotend
off the machine | kept with its heatbreak and thermistor
everything below describes the v3 se as it ran on the stock ender 3 MK8 heatbreak, PTFE-lined to the nozzle, 260 °C ceiling

vendor firmware values
source `Marlin/Configuration.h` | `CrealityOfficial/Ender-3V3-SE` at `e7b2bad8ff23`

| Setting | Value | Line | Means |
|---|---|---|---|
| `TEMP_SENSOR_0` | 1 | 462 | marlin table 1 is the EPCOS 100K curve, klipper `EPCOS 100K B57560G104F` |
| `HEATER_0_MAXTEMP` | 275 | 518 | shutdown threshold |
| `HOTEND_OVERSHOOT` | 15 | 535 | settable ceiling is 275 − 15 = 260 °C |
| `DEFAULT_Kp` / `Ki` / `Kd` | 17.10 / 1.39 / 52.79 | 563–565 | marlin-scaled, not klipper values |
| `EXTRUDE_MINTEMP` | 180 | 677 | |
| `DEFAULT_AXIS_STEPS_PER_UNIT` E | 424.9 | 868 | the v3 se geared extruder, not fitted here |

klipper reference block
no v3 se file ships in klipper `config/` | community file, same block in both repos listed in `references.md`
source `printer-creality-ender3-v3-se-2023.cfg` | `0xD34D/ender3-v3-se-klipper-config` at `deb2cfd73b31`

```
[extruder]
heater_pin: PA1
sensor_type: EPCOS 100K B57560G104F
sensor_pin: PC5
control: pid
# tuned for stock hardware with 200 degree Celsius target
pid_Kp: 27.142
pid_Ki: 1.371
pid_Kd: 134.351
min_temp: 0
max_temp: 260
```

what carries over to this machine
`sensor_type: EPCOS 100K B57560G104F` | the fitted sensor is the stock one | the saved v3 se sensor reads on the same curve
`heater_pin: PA1` | `sensor_pin: PC5` | identical
`max_temp: 260` | the reference ceiling for this hotend
pid 27.142 / 1.371 / 134.351 | starting point only | tuned with the v3 se fan and shroud, not the satsana duct

what does not carry over
`rotation_distance: 7.44` | `step_pin: PB4` | `dir_pin: PB3` | all belong to the v3 se geared extruder and its board
this machine keeps the stock extruder at `rotation_distance: 32.111` on `PB3` / `PB4`
`[heater_fan hotend_fan] pin: PC1` | never add | the heatsink fan here is hard-wired

v3 se config against the reference

| Key | V3 SE `printer.cfg` | Reference | State |
|---|---|---|---|
| `max_temp` | 260 | 260 | holds |
| pid | 21.527 / 1.063 / 108.982 | 27.142 / 1.371 / 134.351 | holds — live set predates two hotends; autotune cannot finish, see below |
| `sensor_type` | EPCOS 100K B57560G104F | same | holds |
| `[verify_heater extruder]` | `max_error: 90`, `check_gain_time: 20`, `heating_gain: 2` | | holds — never widen it to pass a tune |

heater response, measured 2026-10-12 with the thermistor grub screw seated flush
held at 250 °C on the v3 se pid the reading stays within 249.6 to 250.4, fan off
fan stepping 0 to 40 % dips the reading 2.7 °C | back inside ±0.4 °C in about 80 s
dead time about 10 s | reading keeps falling 9 s after the heater goes to full, keeps rising 10 s and 10 °C after it cuts
`PID_CALIBRATE HEATER=extruder TARGET=245` trips `verify_heater` on its second cycle | the bang-bang undershoot runs 12 °C under target for 20 s
the pid was kept | never widen `verify_heater` to pass a tune
an unseated thermistor swings the same hold 247.6 to 253.5 | check the grub screw first on any temperature swing
block cools about 0.9 °C/s with the heater and fan off

v3 se — duct sat on the heater block
satsana duct is modified to clear the v3 se hotend | it mounts | its outlet rests on the heater block, not at the nozzle tip
printed duct touching a block at print temperature softens and deforms | check the outlet for sag after every print
blower air lands on the block, not the extrudate | part cooling is weak | bridges and overhangs suffer first
air on the block is a heat load that scales with fan speed | `PID_CALIBRATE` with the fan at print speed, not off
a `verify_heater` trip when the fan ramps is this, not the limit | never widen `max_error`
fix | lower or re-angle the outlet to the nozzle tip with clearance to the block | remix for this hotend, see [`printed-parts.md`](printed-parts.md)

v3 se — unverified
- heater wattage | a review reports 40 W | meter the cartridge, 24 V 40 W reads about 14.4 Ω
- nozzle | retailer listing gives M6 thread, 16.8 mm long, shared with ender-5 s1 and ender-7 | longer than MK8, do not assume the MK8 spares fit

sources
vendor firmware https://github.com/CrealityOfficial/Ender-3V3-SE | gpl-3.0
vendor specification https://www.creality.com/ae/support/creality-ender-3-v3-se
klipper config https://github.com/0xD34D/ender3-v3-se-klipper-config | https://github.com/bootuz-dinamon/ender3-v3-se-full-klipper
wattage report https://printer-hub.ru/en/posts/creality-ender-3-v3-se-vs-ke-vs-plus
nozzle listing https://www.hta3d.com/en/nozzle-compatible-with-ender-5-s1,-ender-7-and-ender-3-v3-se-0.4mm
resource index https://github.com/pwlgrzs/awesome-resources-for-ender-3-v3-se

verify
`curl -sL https://raw.githubusercontent.com/CrealityOfficial/Ender-3V3-SE/main/Marlin/Configuration.h | rg -n 'TEMP_SENSOR_0 |HEATER_0_MAXTEMP|HOTEND_OVERSHOOT|DEFAULT_K[pid] '`
