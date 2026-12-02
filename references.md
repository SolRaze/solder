references

vendor source and upstream projects this machine is built on


ender 3

vendor upstream release https://github.com/Creality3DPrinting/Ender-3 | gpl-3.0 | kept on disk outside this repo | reference only, never edited

| Directory | Contents | Use for |
|---|---|---|
| `Ender-3 Firmware (Marlin)` | stock marlin source | historical only — this machine runs klipper |
| `Ender-3 Mechanical` | `3DXML` `ASM` `DWG` `F360` `IGS` `STP` `XT` `PDF` `Ender-3 Parts` `Ender-3 BOM.XLS` | frame dimensions | part geometry | printed mods that must bolt to the real thing |
| `Ender-3 PCB` | binary pcb files (3.0 / 5.0) `Ender3_pcb_parts.PDF` `Ender-3 PCBA BOM.xlsx` | board questions the silkscreen cannot answer |
| `Ender-3 Wiring` | `DWG` + `PDF` per cable | main board line | power line | hot bed line | x/e | y | z motor lines | display line |
| `Ender-3 SD` | shipped sd contents | |

wiring pdfs are per-cable drawings | not a board pinout

pin-level truth is klipper `config/generic-creality-v4.2.7.cfg`, in the klipper
container at `/opt/klipper/config/` | what the pin map in
[`electronics.md`](hardware/electronics.md) was verified against

trap `printer-creality-ender3-*.cfg` shipped with klipper are all 4.2.2 maps | never use on this board

ender-3 v3 se

source of the fitted hotend | vendor firmware https://github.com/CrealityOfficial/Ender-3V3-SE | gpl-3.0 | read at `e7b2bad8ff23` | not kept on disk
`Marlin/Configuration.h` holds the hotend sensor table, temperature ceiling and pid defaults
klipper ships no v3 se config | community configs `0xD34D/ender3-v3-se-klipper-config` | `bootuz-dinamon/ender3-v3-se-full-klipper`
extracted values and what carries over in [`hotend.md`](hardware/hotend.md)

trap the community `[extruder]` block carries the v3 se geared extruder and board pins | take the heater, sensor and temperature lines only

pinned versions

klipper `v0.13.0-700-gd6ea62542` | moonraker `v0.10.0-30-g6597123`

pin both to the same commits when rebuilding | runtime and firmware must match

upstream

klipper https://github.com/Klipper3d/klipper
moonraker https://github.com/Arksine/moonraker
mainsail https://github.com/mainsail-crew/mainsail
fluidd https://github.com/fluidd-core/fluidd
prind — source of the `mkuf/klipper` and `mkuf/moonraker` images https://github.com/mkuf/prind
prettygcode https://github.com/Kragrathea/pgcode
kiauh — source of the `gcode_shell_command` extra https://github.com/dw-0/kiauh
orcaslicer https://github.com/SoftFever/OrcaSlicer
ntfy https://github.com/binwiederhier/ntfy
docker-socket-proxy https://github.com/Tecnativa/docker-socket-proxy
nginx-proxy-manager https://github.com/NginxProxyManager/nginx-proxy-manager
ender-3 vendor source https://github.com/Creality3DPrinting/Ender-3
ender-3 v3 se vendor firmware https://github.com/CrealityOfficial/Ender-3V3-SE
ender-3 v3 se klipper config https://github.com/0xD34D/ender3-v3-se-klipper-config | https://github.com/bootuz-dinamon/ender3-v3-se-full-klipper

suppliers

online vendors | local shops

licensing

ender-3 vendor repo gpl-3.0 | vendor source kept for reference | not redistributed from here | outside this repo

printed mod models carry their own licences | recorded per part in [`printed-parts.md`](hardware/printed-parts.md)
