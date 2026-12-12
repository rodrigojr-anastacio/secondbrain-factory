#!/bin/bash
# Coleta finanças/tecnologia (nichos que faltavam nas minerações) via WARP: últimos 60 vídeos longos de cada canal.
YT=~/workspace/fabrica-youtube/tools/.venv/bin/yt-dlp
OUT=bruto/extra.jsonl; : > $OUT
while IFS='|' read -r nicho idioma handle; do
  [ -z "$handle" ] && continue
  timeout 120 $YT --proxy socks5://127.0.0.1:40000 --flat-playlist --playlist-end 60 -J "https://www.youtube.com/$handle/videos" 2>/dev/null \
   | python3 -c "
import json,sys
d=json.load(sys.stdin)
for e in d.get('entries',[]):
  print(json.dumps({'nicho':'$nicho','idioma':'$idioma','canal':d.get('channel') or '$handle','id':e.get('id'),'titulo':e.get('title'),'views':e.get('view_count'),'dur_s':e.get('duration')},ensure_ascii=False))
" >> $OUT
  echo "$handle $(grep -c "\"$nicho\"" $OUT)"
done <<'L'
financas|en|@MarkTilbury
financas|en|@MoneyMacro
financas|en|@TheSwedishInvestor
financas|en|@GrahamStephan
financas|pt|@PrimoRico
financas|pt|@MePoupe
financas|pt|@EconomistaSincero
financas|es|@AprendeyCrece
financas|fr|@ZoneBourse
tecnologia|en|@ColdFusion
tecnologia|en|@MrWhosetheboss
tecnologia|en|@techaltar
tecnologia|en|@Mrwhosetheboss
tecnologia|pt|@CanalTech
tecnologia|es|@topesdegama
tecnologia|fr|@Underscore_
games|en|@SsethTzeentach
games|en|@nexpo
games|en|@TheLoreIsBack
games|en|@NightmareExpo
games|en|@CuriosityShow
games|en|@SomeOrdinaryGamers
L
