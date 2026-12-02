#!/usr/bin/env python3
"""Insert one command per block of the cad temp-tower into its sliced gcode.

    tower.py <in.gcode> <out.gcode> <template> <v0,v1,...> [end command]

Block i (0 at the bed) gets `template` with `{}` replaced by value i, on its
first layer. BASE and BLOCK match `~/Projects/Assets/cad/parts/temp-tower.py`;
change both together. A template starting `M104` drops the slicer's own M104
lines after the first layer so they cannot override a block. The end command is
appended last, to undo state that outlives the print.

    tower.py in.gcode out.gcode "M104 S{}" 250,245,240,235,230
    tower.py in.gcode out.gcode retract 0.4,0.65,0.9,1.15,1.4

Template `retract` scales the slicer's own retraction per block instead of
inserting a command: every negative-E move, wipe moves included, and every pure
E unretract, by value / the gcode's `retraction_length`. The Orca CLI ignores
`use_firmware_retraction` from a project, so G10/G11 is not an option.
"""
import math
import re
import sys
from pathlib import Path

BASE, BLOCK = 1.2, 10.0

src, dst, template, values = sys.argv[1:5]
end = sys.argv[5] if len(sys.argv) > 5 else None
values = values.split(",")
temp = template.startswith("M104")
retract = template == "retract"
text = Path(src).read_text()
if retract:
    base = float(re.search(r"^; retraction_length = ([\d.]+)", text, re.MULTILINE).group(1))
E = re.compile(r" E(-?[\d.]+)")


def scaled(line, f):
    m = E.search(line)
    return f"{line[:m.start(1)]}{float(m.group(1)) * f:.5f}{line[m.end(1):]}"


out, cur, layers = [], None, 0
for line in text.splitlines(keepends=True):
    if line.startswith(";Z:"):
        layers += 1
        z = float(line[3:])
        i = min(max(math.ceil((z - BASE) / BLOCK - 1e-6) - 1, 0), len(values) - 1)
        out.append(line)
        if i != cur:
            cur = i
            cmd = f"; retraction {values[i]}" if retract else template.format(values[i])
            out.append(f"{cmd} ; tower block {i}\n")
        continue
    if retract and layers > 1 and line.startswith("G1 ") and (m := E.search(line)):
        neg = m.group(1).startswith("-")
        pure = re.fullmatch(r"G1 E[\d.]+( F[\d.]+)?\s*", line)
        if neg or pure:
            line = scaled(line, float(values[cur]) / base)
    if temp and layers > 1 and line.startswith("M104 "):
        continue
    out.append(line)
if end:
    out.append(f"{end}\n")
Path(dst).write_text("".join(out))
assert cur == len(values) - 1, f"last block {cur}, tower shorter than {len(values)} blocks?"
