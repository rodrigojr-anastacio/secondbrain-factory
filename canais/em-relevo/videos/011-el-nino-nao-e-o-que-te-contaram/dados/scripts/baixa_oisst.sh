#!/usr/bin/env bash
# Baixa os recortes NOAA OISST v2.1 (PSL THREDDS, domínio público) usados por oisst_calc.py. Uso: baixa_oisst.sh [IDX_ULTIMO_DIA]
# IDX = dia do ano − 1 do último dia disponível em 2026 (27/11 = 330; confira com: curl -gs "$U/sst.day.anom.2026.nc.ascii?time" | tail -1).
# Saída em ~/cache/tmp/el008 (nunca /tmp). Depois: tools/.venv/bin/python dados/scripts/oisst_calc.py ~/cache/tmp/el008 > dados/oisst-008.json
set -euo pipefail
I=${1:-330}; D=~/cache/tmp/el008; mkdir -p "$D"; cd "$D"
U="https://psl.noaa.gov/thredds/dodsC/Datasets/noaa.oisst.v2.highres"
curl -gs --max-time 300 -o n34.ascii "$U/sst.day.anom.2026.nc.ascii?anom[273:1:$I][340:1:379][760:1:959]"   # Niño 3.4, 1/10 → dia I
curl -gs --max-time 300 -o n12.ascii "$U/sst.day.anom.2026.nc.ascii?anom[300:1:$I][320:1:359][1080:1:1119]" # Niño 1+2, 28/10 → dia I
for y in 2026 2015 1997; do curl -gs --max-time 300 -o a$y.ascii "$U/sst.day.anom.$y.nc.ascii?anom[$I:1:$I][280:1:439][600:1:1139]"; done  # área 20S–20N, 150E–75W
for y in 1982 1997 2015; do curl -gs --max-time 300 -o n34_$y.ascii "$U/sst.day.anom.$y.nc.ascii?anom[273:1:333][340:1:379][760:1:959]"; done
ls -la "$D"
