#!/bin/sh
# Max volumetric flow at the heater cap: extrude into air at rising rates, log hotend
# temperature and power. Run on knave with the printer idle, homed or not, bed clear.
#   ssh knave 'sh -s' < flow-test.sh [temp]
# Limit = the first rate where temp drops > 4 C below target or power sits at max_power.
# 1.75 mm filament, 2.405 mm2 section. Each step pushes 60 mm.
T=${1:-240}
M=http://127.0.0.1:7125
curl -s "$M/printer/objects/query?print_stats=state" | grep -qE '"state":"(printing|paused)"' &&
  { echo "print active, not running"; exit 1; }
g() { curl -s -m 300 -X POST "$M/printer/gcode/script" --data-urlencode "script=$1" >/dev/null; }
q() { curl -s "$M/printer/objects/query?extruder=temperature,power" |
      sed 's/.*"temperature":\([0-9.]*\).*"power":\([0-9.]*\).*/\1 \2/'; }
g "M109 S$T
M83
G1 E20 F150
G4 P5000"
for v in 6 7 8 9 10 11 12 13 14; do
  f=$(awk "BEGIN{printf \"%d\", $v/2.405*60}")
  g "G1 E60 F$f
M400" &
  min=999; pmax=0
  while kill -0 $! 2>/dev/null; do
    read -r t p <<EOF
$(q)
EOF
    min=$(awk "BEGIN{print ($t<$min)?$t:$min}"); pmax=$(awk "BEGIN{print ($p>$pmax)?$p:$pmax}")
    sleep 0.5
  done
  echo "$v mm3/s  F$f  min ${min} C  max power ${pmax}"
  g "M109 S$T
G4 P3000"
done
g "G1 E-1 F1800"
