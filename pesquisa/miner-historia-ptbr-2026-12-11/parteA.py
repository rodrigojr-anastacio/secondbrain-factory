"""Parte A: diagnóstico interno historia-ptbr (só leitura no banco vida)."""
import csv, os, psycopg
P = os.path.dirname(os.path.abspath(__file__))
c = psycopg.connect("dbname=vida"); cur = c.cursor()
def q(sql, a=()):
    cur.execute(sql, a); return cur.fetchall()
S = 'historia-ptbr'
vids = q("select numero,titulo,youtube_id,publicado_em,duracao_s,biblia_versao,status,id from youtube.videos where canal_slug=%s and youtube_id is not null order by numero", (S,))
out = []
for num, tit, yid, pub, dur, bv, st, vid in vids:
    r = dict(numero=num, youtube_id=yid, titulo=tit, status_db=st, biblia=bv, publicado_db=pub, duracao_s=dur)
    d = q("select min(data) filter (where views>0), sum(views), sum(minutos), sum(inscritos_ganhos), sum(inscritos_perdidos), sum(likes), sum(comentarios), sum(compartilhamentos) from youtube.analytics_video_dia where video_id=%s", (yid,))[0]
    first, tot = d[0], d[1] or 0
    r.update(primeira_data_com_views=first, views_total_analytics=tot, minutos_total=d[2], insc_ganhos=d[3], insc_perdidos=d[4], likes=d[5], comentarios=d[6], shares=d[7])
    if first:
        for lab, n in (("views_48h", 2), ("views_7d", 7), ("views_28d", 28)):
            r[lab] = q("select coalesce(sum(views),0) from youtube.analytics_video_dia where video_id=%s and data>=%s and data< %s::date+%s", (yid, first, first, n))[0][0]
    ct = q("select views from youtube.videos_contador where video_id=%s order by lido_em desc limit 1", (yid,))
    r['views_contador_api'] = ct[0][0] if ct else ''
    pm = q("select avg(pct_media), sum(minutos)/nullif(sum(views),0) from youtube.analytics_video_dia where video_id=%s and views>0", (yid,))[0]
    r['pct_media_dia_avg'] = round(float(pm[0]), 1) if pm[0] is not None else ''
    r['min_assistidos_por_view'] = round(float(pm[1]), 2) if pm[1] is not None else ''
    s = q("select impressoes,ctr_pct,pct_visualizada,media_assistida_s,exportado_em from youtube.studio_video where youtube_id=%s order by exportado_em desc limit 1", (yid,))
    r.update(studio_impressoes=s[0][0] if s else '', studio_ctr=s[0][1] if s else '', studio_pct_visualizada=s[0][2] if s else '', studio_media_s=s[0][3] if s else '', studio_exportado=s[0][4] if s else '')
    a = q("select sum(impressoes), sum(views) from youtube.alcance_diario where video_id=%s and origem='0'", (yid,))  # origem 0 = total?
    r['alcance_origem0_imp'] = a[0][0] or ''
    a = q("select sum(impressoes), case when sum(impressoes)>0 then round(100.0*sum(views)/sum(impressoes),2) end from youtube.alcance_diario where video_id=%s and origem is null", (yid,))
    r['alcance_null_imp'] = a[0][0] or ''
    # retencao: ultima rodada
    ret = q("select ratio,audiencia_ratio,retencao_relativa from youtube.analytics_retencao where video_id=%s and rodada=(select max(rodada) from youtube.analytics_retencao where video_id=%s) order by ratio", (yid, vid and yid))
    r['ret_pontos'] = len(ret)
    if ret and dur:
        pts = [(float(x[0]), float(x[1])) for x in ret]
        for s_ in (10, 30, 60):
            rr = s_ / dur
            near = min(pts, key=lambda p: abs(p[0] - rr))
            r[f'audiencia_{s_}s'] = round(near[1], 3)
        r['audiencia_50pct_video'] = round(min(pts, key=lambda p: abs(p[0]-0.5))[1], 3)
        r['audiencia_fim'] = round(pts[-1][1], 3)
        r['ret_rel_media_primeiros60s'] = round(sum(float(x[2]) for x in ret if float(x[0]) <= 60/dur and x[2] is not None) / max(1, len([x for x in ret if float(x[0]) <= 60/dur and x[2] is not None])), 3)
    tr = q("select origem, sum(views) from youtube.analytics_trafego where video_id=%s group by 1", (yid,))
    tt = sum(x[1] for x in tr) or 1
    for o in ('SUBSCRIBER', 'RELATED_VIDEO', 'YT_SEARCH', 'NO_LINK_OTHER', 'YT_CHANNEL', 'YT_OTHER_PAGE', 'END_SCREEN', 'PLAYLIST', 'EXT_URL'):
        v = sum(x[1] for x in tr if x[0] == o); r['trafego_' + o] = v
    r['trafego_total'] = tt if tr else 0
    ev = q("select letra,vencedora,share_pct,titulo from youtube.embalagem_variantes where video_id=%s order by letra", (vid,))
    r['ab_variantes'] = len(ev); r['ab_vencedora'] = ','.join(x[0] for x in ev if x[1]) or ''
    out.append(r)
keys = []
for r in out:
    for k in r:
        if k not in keys: keys.append(k)
with open(P + "/nossos-videos.csv", "w", newline="") as f:
    w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(out)
# tendência: semana
rows = q("select date_trunc('week',data)::date sem, sum(views), sum(minutos), sum(inscritos_ganhos), sum(inscritos_perdidos), count(distinct video_id) filter (where views>0) from youtube.analytics_video_dia where canal_slug=%s group by 1 order by 1", (S,))
mc = q("select data,inscritos,views,videos from youtube.metricas_canal where channel_id='UCpw08sVZG1QZp-3spPcwWxQ' order by data")
with open(P + "/nossos-tendencia.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["bloco", "data_ou_semana", "views", "minutos", "insc_ganhos", "insc_perdidos", "videos_ativos_ou_total", "inscritos_total_canal"])
    for r in rows: w.writerow(["semana_analytics_video_dia", *r[:3], r[3], r[4], r[5], ""])
    for d, i, v, n in mc: w.writerow(["snapshot_diario_metricas_canal", d, v, "", "", "", n, i])
# trafego detalhe
det = q("select tipo,detalhe,detalhe_titulo,detalhe_canal,sum(views) from youtube.analytics_trafego_detalhe where canal_slug=%s and lido_em=(select max(lido_em) from youtube.analytics_trafego_detalhe where canal_slug=%s) group by 1,2,3,4 order by 5 desc limit 60", (S, S))
with open(P + "/nossos-trafego-detalhe.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["tipo", "detalhe", "titulo", "canal", "views"]); w.writerows(det)
print(len(out), "videos;", len(rows), "semanas")
