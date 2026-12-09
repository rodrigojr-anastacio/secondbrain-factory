#!/usr/bin/env bash
# Em Relevo 011: recortes NOAA OISST v2.1 (PSL THREDDS, domínio público). Niño 3.4 (0,25°) e trópicos 20S–20N (passo 1°) por dia.
# Uso: baixa_011.sh <IDX último dia de 2026>. Saída em ~/cache/tmp/el011 (nunca /tmp).
set -euo pipefail
I=$1; D=~/cache/tmp/el011; mkdir -p "$D"; cd "$D"
U="https://psl.noaa.gov/thredds/dodsC/Datasets/noaa.oisst.v2.highres"
get(){ [ -s "$2" ] && return 0; for t in 1 2 3; do curl -gs --max-time 600 -o "$2" "$1" && [ -s "$2" ] && return 0; sleep 5; done; echo "falhou $2"; }
get "$U/sst.day.anom.2026.nc.ascii?anom[273:1:$I][340:1:379][760:1:959]" n34_2026.ascii
get "$U/sst.day.anom.2026.nc.ascii?anom[273:1:$I][280:4:439][0:4:1439]" tr_2026.ascii
for y in 1982 1997 2015 2023; do
  get "$U/sst.day.anom.$y.nc.ascii?anom[273:1:364][340:1:379][760:1:959]" n34_$y.ascii
  get "$U/sst.day.anom.$y.nc.ascii?anom[273:1:364][280:4:439][0:4:1439]" tr_$y.ascii
  n=$((y+1))
  get "$U/sst.day.anom.$n.nc.ascii?anom[0:1:58][340:1:379][760:1:959]" n34_${n}jf.ascii
  get "$U/sst.day.anom.$n.nc.ascii?anom[0:1:58][280:4:439][0:4:1439]" tr_${n}jf.ascii
done
ls -la "$D"
