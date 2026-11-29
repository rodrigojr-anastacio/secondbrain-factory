"""Amostra B2 (29/11/2026): mesma voz e roteiro da B; troca planos por trechos de vídeo real (regra do Rodrigo: 1º material liberado,
terceiros ≤ 5 s cada, sem áudio, em moldura, crédito em tela; total de terceiros ≤ 15–20%).
1) recorta os trechos (sem áudio, 30 fps) em remotion/public/clips/b2_*.mp4
2) gera remotion/src/timeline-B2.json a partir do timeline-B.json
3) mede tempo de terceiros × liberados e grava b2_medicao.json
Uso: python3 tools/b2.py [--sem-corte]"""
import json, os, subprocess, sys, copy

AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BR = f"{AQ}/midia/filme/brutos"; TP = f"{AQ}/midia/filme/terceiros"; CL = f"{AQ}/remotion/public/clips"
FPS = 30

# id do plano → trecho. tipo: liberado | terceiro. moldura: TVRetro | Polaroid. crop: '43c' (4:3 centro) | '43e' (4:3 à esquerda) | None
TRECHOS = {
    "H1-2": dict(arq="b2_kerbangers_bolas_1977.mp4", src=f"{TP}/RfyTryEb8aA.mp4", ini=21.0, tipo="terceiro", moldura="TVRetro", crop="43c",
                 cred="Source: Smitty's TV ad, 1977 · FuzzyMemories.TV", link="https://www.youtube.com/watch?v=RfyTryEb8aA",
                 dono="Smitty's (anunciante) / acervo FuzzyMemories.TV (Museum of Classic Chicago Television)", ano="1977",
                 mostra="close das bolas de plástico se chocando (sem pessoas, sem logo)"),
    "L1-2": dict(arq="b2_cpsc_recall_lawndarts_caixa.mp4", src=f"{BR}/9XbUdcLUayo.mp4", ini=4.0, tipo="liberado", moldura="TVRetro", crop="43c",
                 cred="Source: U.S. CPSC, 2022 (CC BY)", link="https://www.youtube.com/watch?v=9XbUdcLUayo",
                 dono="U.S. Consumer Product Safety Commission (canal oficial)", ano="2022",
                 mostra="caixa original de lawn darts girando (vídeo 'CPSC Recall History | Lawn Darts')"),
    "L2-2": dict(arq="b2_wfaa_dardo_crava_1970.mp4", src=f"{TP}/91vmMZrCxpk.mp4", ini=24.5, tipo="terceiro", moldura="TVRetro", crop="43c",
                 cred="Source: WFAA-TV, 1970 · SMU Jones Film", link="https://www.youtube.com/watch?v=91vmMZrCxpk",
                 dono="WFAA-TV (Dallas) / G. William Jones Film and Video Collection, SMU", ano="1970",
                 mostra="dardo cai do alto e crava de ponta no gramado, dentro do aro (sem pessoas)"),
    "L4-2": dict(arq="b2_cpsc_enfermeira_pronto-socorro_1974.mp4", src=f"{BR}/Iqyo8i9hGDM.mp4", ini=140.0, tipo="liberado", moldura="TVRetro", crop="43c",
                 cred="Source: U.S. CPSC, 1974 (CC BY)", link="https://www.youtube.com/watch?v=Iqyo8i9hGDM",
                 dono="U.S. Consumer Product Safety Commission (canal oficial)", ano="1974 (estimado)",
                 mostra="enfermeira de hospital anotando relato (coleta de dados de lesões; adultos, ninguém ferido)"),
    "L6-2": dict(arq="b2_cpsc_recall_lawndarts_banned.mp4", src=f"{BR}/9XbUdcLUayo.mp4", ini=9.0, tipo="liberado", moldura="TVRetro", crop="43e",
                 cred="Source: U.S. CPSC, 2022 (CC BY)", link="https://www.youtube.com/watch?v=9XbUdcLUayo",
                 dono="U.S. Consumer Product Safety Commission (canal oficial)", ano="2022",
                 mostra="cartela 'BANNED 1988 · Destroy & Discard' + caixa original + dardo"),
    "C1-2": dict(arq="b2_kerbangers_balanco_1977.mp4", src=f"{TP}/RfyTryEb8aA.mp4", ini=11.0, tipo="terceiro", moldura="TVRetro", crop="43c",
                 cred="Source: Smitty's TV ad, 1977 · FuzzyMemories.TV", link="https://www.youtube.com/watch?v=RfyTryEb8aA",
                 dono="Smitty's (anunciante) / acervo FuzzyMemories.TV (Museum of Classic Chicago Television)", ano="1977",
                 mostra="bolas de clacker balançando em close (sem pessoas, sem logo)"),
    "C1-4": dict(arq="b2_klackers_bolas_c1970.mp4", src=f"{TP}/qlKU4BEZoM0.mp4", ini=45.0, tipo="terceiro", moldura="Polaroid", crop="43c",
                 cred="Source: Miracle Klackers TV ad, c. 1970", link="https://www.youtube.com/watch?v=qlKU4BEZoM0",
                 dono="Miracle Klackers (anunciante; fabricante não identificado) / upload The Global Commercial Preservation Consortium", ano="c. 1970",
                 mostra="as duas bolas se chocando sobre fundo liso (sem pessoas, sem embalagem/logo)"),
    "C4-2": dict(arq="b2_cpsc_investigador_porto_2018.mp4", src=f"{BR}/1WQie4cKJLk.mp4", ini=14.6, tipo="liberado", moldura="TVRetro", crop="43c",
                 cred="Source: U.S. CPSC, 2018 (CC BY)", link="https://www.youtube.com/watch?v=1WQie4cKJLk",
                 dono="U.S. Consumer Product Safety Commission (canal oficial)", ano="2018",
                 mostra="investigador federal (de costas, jaqueta 'FEDERAL INVESTIGATOR') inspecionando caixas apreendidas num armazém"),
    "C3-3": dict(arq="b2_cpsc_teste_queda_2022.mp4", src=f"{BR}/WqvNZ338cQ4.mp4", ini=27.9, tipo="liberado", moldura="TVRetro", crop="43c",
                 cred="Source: U.S. CPSC, 2022 (CC BY)", link="https://www.youtube.com/watch?v=WqvNZ338cQ4",
                 dono="U.S. Consumer Product Safety Commission (canal oficial, laboratório NPTEC)", ano="2022",
                 mostra="máquina de teste de queda/impacto do laboratório da CPSC (capacete cai na bigorna; sem pessoas)"),
}
# planos que já eram vídeo real na B (mantidos; só o crédito muda para o padrão "Source: dono, ano")
JA_REAIS = {
    "C1-5": dict(tipo="liberado", cred="Source: U.S. CPSC, 1979 (CC BY)", link="https://www.youtube.com/watch?v=dzI--gV1YJs",
                 dono="U.S. Consumer Product Safety Commission (canal oficial)", ano="1979 (estimado)", src_ini="0:18,5", arq="filme_criancas-parquinho_1979.mp4",
                 mostra="parquinho com crianças de longe/de costas (PSA 'Playground Safety')"),
    "C3-4": dict(tipo="liberado", cred="Source: U.S. CPSC, 1974 (CC BY)", link="https://www.youtube.com/watch?v=Iqyo8i9hGDM",
                 dono="U.S. Consumer Product Safety Commission (canal oficial)", ano="1974 (estimado)", src_ini="3:33,0", arq="filme_teste-laboratorio-impacto_1974.mp4",
                 mostra="pêndulo de impacto estilhaça painel de vidro (laboratório da CPSC)"),
}
ROTULO_NOVO = {"C4-2": [{"txt": "≈ 4,600 SEIZED", "x": 0.68, "y": 0.22, "cor": "vermelho", "t": 14, "rot": -4}],
               "L6-2": [{"txt": "BANNED · DEC 19, 1988", "x": 0.66, "y": 0.2, "cor": "vermelho", "t": 16, "rot": -4}],
               "C3-3": [{"txt": "5 LB · 48 IN · 10 DROPS", "x": 0.66, "y": 0.2, "cor": "amarelo", "t": 14, "rot": -4}],
               "L1-2": []}  # L1-2 sem rótulo: o contador de 1 milhão vem logo depois (L1-3)
LEGENDA_POLAROID = {"C1-4": "ON TV, 1970s"}


def corta(t, dur_s):
    os.makedirs(CL, exist_ok=True)
    vf = {"43c": "crop=min(iw\\,ih*4/3):ih", "43e": "crop=min(iw\\,ih*4/3):ih:0:0", None: "null"}[t["crop"]]
    vf += ",scale=-2:720,fps=30,setsar=1"
    out = f"{CL}/{t['arq']}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t["ini"]), "-i", t["src"], "-t", f"{dur_s:.3f}", "-an", "-vf", vf,
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", out], check=True)
    return out


def main():
    tl = json.load(open(f"{AQ}/remotion/src/timeline-B.json"))
    novo = copy.deepcopy(tl); novo["variante"] = "B2"
    med = {"duracao_s": round(tl["durationInFrames"] / FPS, 2), "trechos": []}
    for p in novo["planos"]:
        pid = p["id"]
        if pid in TRECHOS:
            t = TRECHOS[pid]; dur_s = p["dur"] / FPS
            if "--sem-corte" not in sys.argv: corta(t, dur_s + 0.2)
            rot = ROTULO_NOVO.get(pid, p.get("rotulos", []))
            base = {"id": pid, "from_": p["from_"], "dur": p["dur"], "rotulos": rot}
            if p.get("trans"): base["trans"] = p["trans"]
            if t["moldura"] == "TVRetro":
                base.update(tipo="TVRetro", clip=t["arq"], cred=t["cred"], fundo="memphis-roxo" if t["tipo"] == "terceiro" else "memphis")
            else:
                base.update(tipo="Polaroid", img=t["arq"], legenda=LEGENDA_POLAROID.get(pid, ""), rot=-4, cred=t["cred"])
            p.clear(); p.update(base)
            med["trechos"].append(dict(plano=pid, ini_video_s=round(p["from_"] / FPS, 2), dur_s=round(dur_s, 2), tipo=t["tipo"], moldura=t["moldura"],
                                       arq=t["arq"], link=t["link"], dono=t["dono"], ano=t["ano"], cred=t["cred"], mostra=t["mostra"],
                                       in_s=t["ini"], out_s=round(t["ini"] + dur_s, 2)))
        elif pid in JA_REAIS:
            j = JA_REAIS[pid]; p["cred"] = j["cred"]
            if pid == "C3-4":
                p.update(tipo="Polaroid", img=p.pop("clip"), legenda="CPSC LAB, 1974", rot=4)
            med["trechos"].append(dict(plano=pid, ini_video_s=round(p["from_"] / FPS, 2), dur_s=round(p["dur"] / FPS, 2), tipo=j["tipo"], moldura=p["tipo"],
                                       arq=j["arq"], link=j["link"], dono=j["dono"], ano=j["ano"], cred=j["cred"], mostra=j["mostra"], in_s=j["src_ini"], out_s=None))
    med["trechos"].sort(key=lambda x: x["ini_video_s"])
    for k in ("terceiro", "liberado"):
        s = sum(x["dur_s"] for x in med["trechos"] if x["tipo"] == k)
        med[f"{k}_s"] = round(s, 2); med[f"{k}_pct"] = round(100 * s / med["duracao_s"], 1); med[f"{k}_n"] = sum(1 for x in med["trechos"] if x["tipo"] == k)
    med["maior_terceiro_s"] = max(x["dur_s"] for x in med["trechos"] if x["tipo"] == "terceiro")
    ini = [x["ini_video_s"] for x in med["trechos"]]
    med["intervalos_s"] = [round(b - a, 1) for a, b in zip([0] + ini, ini + [med["duracao_s"]])]
    json.dump(novo, open(f"{AQ}/remotion/src/timeline-B2.json", "w"), ensure_ascii=False, indent=1)
    json.dump(med, open(f"{AQ}/b2_medicao.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in med.items() if k != "trechos"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
