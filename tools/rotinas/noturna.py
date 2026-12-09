#!/usr/bin/env python
"""Fábrica noturna (14/11/2026, decisão do Rodrigo): 4 vídeos por canal por semana, produzidos de noite.

Dias fixos (16/11/2026, Rodrigo: produção desacoplada da publicação): produz 1 vídeo por canal nas noites de
SÁBADO, DOMINGO, SEGUNDA e TERÇA (20:00; timer fabrica-noturna); quarta, quinta e sexta não produz. Quem escolhe o
dia de ir ao ar é o Rodrigo, na hora do upload; a fábrica só sugere a janela (backlog.JANELA): sáb → dom ou seg;
dom → seg ou qua; seg → qua ou sex; ter → sex ou sáb.

Subcomandos (tools/rotinas/noturna.sh <sub> …):
  planejar [--noite AAAA-MM-DD] [--dry-run] [--forcar] [--sem-telegram] [--canal X]
        20:00 (só em noite de produção). Pré-voo (Gemini/fal/Fish/Runpod, Max semanal, Drive, disco) → pauta: por canal,
        o item agendado para esta noite (senão o 1º agendado/proposto do backlog vivo, ordem da nota) →
        youtube.videos + pasta + briefs ETAPA1/2 (modelos BRIEF-lote-MODELO-*) → fila (e1 Opus, e2 Sonnet
        --depende-de, prazo 07:00) → backlog em_producao. Falta de recurso: produz o que couber, na ordem do
        prioridade de CANAIS, e avisa no Telegram.
  vigia [--sem-telegram]
        a cada 10 min (timer fabrica-noturna-vigia): sincroniza status; embalagem reprovada no crivo (BLOQUEIO.md)
        → descarta o tema e põe o próximo do backlog NA MESMA NOITE (1×, até LIMITE_SUBSTITUTO); vídeo pronto →
        entrega no Drive (entrega_drive.py → tools/entregar_drive.sh, conferindo o tamanho do video.mp4 no destino;
        out/video.mp4 vira entrega/video.mp4; publicado ou já no Drive não reenvia; também pega vídeo pronto de job
        manual/retomada fora do lote, desde ENTREGA_DESDE) se houver espaço, senão fica na
        fila de entrega e avisa 1× no Telegram.
  manha [--noite AAAA-MM-DD] [--sem-telegram] [--dry-run]
        07:30 (timer fabrica-noturna-manha): resumo curto por canal no Telegram (pronto?, título aprovado,
        "pode ir ao ar: qua ou sex", Drive, custo da noite, falhas).
Imagens escalonadas (24/11/2026, Rodrigo): 2 vídeos por noite, mas a geração de imagens pelo Codex é um vídeo de cada
vez: ORDEM_IMAGENS (padrão dossie-es → historia-ptbr; o Dossier SEMPRE primeiro). As etapas 1 dos dois rodam juntas às
20:00; o e2 do 2º só sobe quando o 1º avisa que terminou as imagens (tools/codex_janela.py; fallbacks: 1º falhou/travou,
reset da janela, 02:00 sem o 1º ter começado). Registro da noite: ~/cache/img_codex/noite-<data>.json. Prazo: 1º 07:00
(PRAZO_HORA), 2º 10:00 (PRAZO_HORA_2). No 429 do Codex o job espera o reset (pausado_codex na fila), sem fallback pago.
Tabelas: youtube.backlog, youtube.calendario_semanas, youtube.producao_noturna, youtube.noites (tools/db/schema_backlog.sql).
Config opcional: ~/.config/fabrica/noturna.env (chaves abaixo em PADRAO).
"""
import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import backlog as B  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import codex_janela as CJ  # noqa: E402
import entrega_drive as ED  # noqa: E402
from psycopg.types.json import Jsonb  # noqa: E402

REPO, TZ = B.REPO, B.TZ
REF = Path.home() / "workspace/referencias"
FILA = REPO / "tools/fila.sh"
LOGDIR = Path.home() / "workspace/relatorios/noturna"
PADRAO = {
    "CANAIS": "dossie-es,em-relevo,historia-ptbr,lugares-guerra-en",  # ordem = prioridade no corte (28/11/2026: Dossier 1º, Em Relevo depois)
    "INICIO": "2026-11-15",         # 1ª noite de produção (Rodrigo: começa dom 15/11 20:00); antes disso o timer não faz nada
    "PRAZO_HORA": "07:00",
    "PRAZO_HORA_2": "10:00",        # 24/11/2026: prazo do 2º vídeo da noite (as imagens dele esperam o 1º)
    "ORDEM_IMAGENS": "dossie-es,historia-ptbr",  # 24/11/2026 (Rodrigo): ordem das imagens pelo Codex; o Dossier sempre 1º
    "IMGS_POR_VIDEO": "195", "SEG_POR_IMG": "20", "VOZ_MIN": "20",  # só para a previsão do dry-run
    "LIMITE_SUBSTITUTO": "03:30",   # depois disso, embalagem reprovada não ganha substituto na mesma noite
    "FOLGA_FAL": "5", "FOLGA_FISH": "2", "FOLGA_RUNPOD": "1", "FOLGA_GEMINI": "2",
    "DISCO_MIN_GB": "8", "DISCO_POR_VIDEO_GB": "4",
    "MAX_SEMANA_CORTE": "90",       # % semanal do Max: acima disso produz no máx. MAX_SEMANA_CORTE_N vídeos
    "MAX_SEMANA_CORTE_N": "2", "MAX_SEMANA_PARAR": "97",
    "MAX_LEITURA_VELHA_H": "24",
    "ENTREGA_DESDE": "2026-12-01",  # 08/12/2026: entrega avulsa (job manual/retomada) só de vídeo criado desde esta data
    "ENTREGA_MP4_MIN": "20",        # mp4 parado há >= N min antes da entrega avulsa (o job já terminou de gravar)
}
# Necessidade estimada por vídeo (US$), de financas.consumo (média dos vídeos 013+ em 14/11/2026) + reserva.
NECESSIDADE = {
    # 24/11/2026 (Rodrigo: não recarrega a Gemini): historia-ptbr e dossie-es geram pelo Codex (US$ 0) e, no limite de cota,
    # ESPERAM o reset; a Gemini virou reserva opcional (RESERVA_OPCIONAL), sem corte por saldo baixo.
    "historia-ptbr": {"Fish Audio": 0.8, "Runpod": 0.5},
    "dossie-es": {"Fish Audio": 0.4, "Runpod": 0.5},   # até 015: fal 9,5 (nano-banana); 23/11: Gemini 2,0 de reserva
    "lugares-guerra-en": {"fal.ai": 1.0, "Fish Audio": 0.5, "Runpod": 0.5},  # IA só na thumb
    "em-relevo": {"Runpod": 0.6},                                           # sem IA de cena; voz ElevenLabs
    "come-again": {"Fish Audio": 0.5, "Runpod": 0.5},                      # 29/11/2026: Codex (US$ 0) + vídeo real; fora do noturna.env até o Rodrigo decidir
}
# Fallback pago opcional dos canais Codex: só aparece no pré-voo; o img_codex.py só usa se saldo − custo ≥ FOLGA_GEMINI.
RESERVA_OPCIONAL = {"historia-ptbr": {"Google Gemini API": 2.0}, "dossie-es": {"Google Gemini API": 2.0}}
TETO = {"historia-ptbr": 8, "dossie-es": 12, "lugares-guerra-en": 4, "em-relevo": 3, "come-again": 4}
FOLGA_DE = {"fal.ai": "FOLGA_FAL", "Fish Audio": "FOLGA_FISH", "Runpod": "FOLGA_RUNPOD", "Google Gemini API": "FOLGA_GEMINI"}

REGRAS_CANAL = {
    "historia-ptbr": """- Canal **História em minutos** (pt-BR), molde **History in Minutes, bíblia v2**: narrativa contínua, eras ligadas por causa→consequência ("mas… então…"), fio condutor, "guarde isso" pagos depois; bonequinhos de cabeça redonda. Bíblia: `canais/historia-ptbr/biblia/` (prevalece).
- **Não leia `canais/dossie-es/`** nem copie nada de outro canal. Referência de código/estrutura: SOMENTE os últimos vídeos deste canal (`videos/007-russia` em diante, checklist v2 com nota).
- Imagens **pelo Codex** (`canal.yaml` `visual.gerador: codex`; fallback Gemini só para falha pontual e só com saldo acima da folga; **no limite de cota o Codex espera o reset**, 24/11/2026; **não edite** `canal.yaml`, `tools/img_*`, `skills/imagens`, `skills/thumbnail`). Na noite, as imagens do História vêm **depois** das do Dossier (portão da fila). Nos prompts de época, diga o que **não** pode aparecer (o Codex inventa marcos fora de época; `conhecimento/anti-padroes.md` §3d). Voz Fish drama-3 (`canal.yaml`).
- Feche no presente com 1 frase neutra. Guerra/regimes: seriedade e neutralidade factual, sem imagens gráficas (política de anúncios).""",
    "dossie-es": """- Canal **Dossier en Minutos** (espanhol), molde **Archive in Minutes**: capítulos "EXPEDIENTE N", hook por anedota, carimbos e SFX nas transições; graphic novel em tinta. Bíblia: `canais/dossie-es/biblia/` (prevalece).
- **Não leia `canais/historia-ptbr/`** nem copie nada de outro canal. Referência de código/estrutura: SOMENTE os últimos vídeos deste canal (`videos/016-mkultra`, `017-gulag`: `build.py` com o CTA da HQ, `Video.jsx`).
- Imagens **pelo Codex** desde o MKUltra (23/11/2026, teste do Rodrigo: vídeo inteiro, cenas e thumbs; `canal.yaml` `visual.gerador: codex` com 3 refs do 015 + `ref_instrucao`; fallback Gemini só para falha pontual e só com saldo acima da folga; **no limite de cota o Codex espera o reset**, 24/11/2026; a fal está sem saldo: **não use `img_fal.py` nem `img_gemini.py` direto**). Na noite, as imagens do Dossier vão **primeiro**; ao terminar, o `img_codex.py` avisa e libera as do História. Comando e lotes em `skills/imagens/SKILL.md` (`img_codex.py … --paralelo 3`, ~25 cenas por comando, rode até 0 faltando). **Não edite** `canal.yaml`, `tools/img_*`, `skills/imagens`, `skills/thumbnail`. Rode o detector de moldura/letreiro do vídeo anterior no fim, como sempre. No relatório: imagens Codex × Gemini e o estado da janela (`tools/codex_janela.py status`). Voz Fish (`canal.yaml`).
- Organizações nazistas/temas sensíveis: sem runas, suástica ou símbolos na thumb e nas imagens; tom de vítimas e julgamento. Organização viva: atribua toda acusação ("según X").
- **CTA de inscrição (27/11/2026, decisão do Rodrigo):** frase fixa `TEXTO` de `canais/dossie-es/cta/inscricao/inscricao.py` como último bloco de um expediente, ~60% (55–70%), ≥ 2 min do CTA da HQ, e o botão SUSCRÍBETE. Etapa 1: `inscricao.py roteiro $V` APROVADO. Etapa 2: `inscricao.py montar $V` depois do `build.py` e antes do render; `inscricao.py qa $V` no QA. Passo a passo: `canais/dossie-es/cta/inscricao/LEIA.md`.""",
    "lugares-guerra-en": """- Canal **Clearance Required** (inglês): lugares militares famosos que não se pode visitar + os documentos públicos que explicam por quê. Bíblia: `canais/lugares-guerra-en/biblia/` (prevalece).
- Não leia nem copie os canais `historia-ptbr`/`dossie-es`. Referência de código/estrutura: SOMENTE `videos/002-bikini` e `003-gettysburg`.
- **Acervo real** (NARA, DoD/DVIDS, LOC, Wikimedia PD/CC com licença conferida por arquivo); **IA só na base da thumb** (fal conforme `canal.yaml`). Créditos só na descrição. Voz conforme `canal.yaml`.
- Restos humanos/vítimas: nada de ossadas ou corpos na tela, nada de "dead/death" no título.""",
    "come-again": """- Canal **Come Again?** (@ComeAgainFiles, inglês), série **Pulled From Shelves**: produtos que foram vendidos, machucaram gente e mudaram uma lei; eixo "o que mudou depois". Bíblia: `canais/come-again/biblia/` (prevalece; gabarito = amostra B2).
- **Não leia nem copie os outros canais** (nem o antigo `lugares-guerra-en`, que tinha outro tema). Remotion: copie `canais/come-again/remotion/` (README) para o vídeo. **SFX (Rodrigo 09/12/2026): texto/informação na tela entra SEM som (nada de pop/ding/bip); só whoosh de capítulo e stamp em carimbo real (0.45). Use `remotion/tools/sfx_hooks.mjs` e `gabarito-b2/tools/mix.py` atuais; não copie `tools/sfx_hooks.mjs` dos vídeos 001–003.**
- **Sem clipe de IA.** Stills pelo Codex (`canal.yaml`) + componentes do canal + vídeo real a cada ~10–15 s com a regra de `biblia/fair-use.md` (terceiros ≤ 5 s cada, sem áudio, em moldura, total ≤ 15–20% medido; crédito "Source: dono, ano" na tela e na descrição).
- Hook dos modelos ("From X… to Y… these are the most dangerous [X] ever sold. But first…"); nada de criança vítima/família, ferimento, astro, música de terceiros; sem "deadliest/died/killed" no título.""",
    "em-relevo": """- Canal **Em Relevo** (pt-BR): clima e geografia do Brasil em mapa 3D/satélite + fotos reais grandes. **Sem IA de cena.** Bíblia: `canais/em-relevo/biblia/` (README, roteiro, titulo, thumb, visual, voz; prevalece) e `canais/em-relevo/canal.yaml`; padrão do mapa em `pesquisa/estilo-mapa-relevo-3d/PADRAO.md`. As regras de lote de `~/workspace/referencias/BRIEF-lote-fds-COMUM.md` valem, **exceto a seção Entrega** (aqui quem entrega é a rotina noturna).
- **Não leia nem copie os outros canais.** Pipeline/código: copie do último vídeo deste canal (`canais/em-relevo/videos/005-enchente-porto-alegre-2024/`, e `004-el-nino-1983/`), sem `node_modules` (faça symlink para `../../002-el-nino-2026/remotion/node_modules`, como o 005). Escreva só na sua pasta `canais/em-relevo/videos/NNN-slug/`. **Temporada Super El Niño (aprovada pelo Rodrigo em 28/11/2026):** este vídeo é um dos 6 da temporada; leia `canais/em-relevo/temporada-el-nino/PROPOSTA.md` (e `embalagem/`, `mercado/`, `retencao/` da mesma pasta) e as seções "Temporada El Niño — aprovada" de `roteiro.md`, `titulo.md` e `thumb.md` da bíblia: 11 melhorias de retenção e o novo padrão de thumb claro valem.
- Imagens: Landsat/USGS, NOAA, INMET, NASA (GPM/IMERG via Earthdata, `~/.segredos/nasa/earthdata.env`), Wikimedia com licença conferida por arquivo, arquivos públicos com licença clara. **Nenhuma imagem da Globo/TV.** Créditos só na descrição, nunca em tela. Voz ElevenLabs conforme `canal.yaml` (confira o saldo de caracteres).
- Thumb: 3 padrões visuais diferentes (A/B/C), e no máximo 1 de mapa escuro (`biblia/thumb.md`: as 3 da seca 1877 eram mapa escuro + número e deram CTR 0,8%).
- Números com fonte primária (sem fonte vira "segundo X" ou sai). Sem alarmismo em previsão: probabilidades com fonte. Sem cadáver, sem "morte" no título, sem anunciar o próximo vídeo.""",
}


def cfg():
    c = dict(PADRAO)
    f = Path.home() / ".config/fabrica/noturna.env"
    if f.exists():
        for ln in f.read_text().splitlines():
            if "=" in ln and not ln.strip().startswith("#"):
                k, v = ln.split("=", 1)
                c[k.strip()] = v.strip()
    return c


def log(msg):
    linha = f"{datetime.now(TZ):%Y-%m-%d %H:%M:%S} {msg}"
    print(linha)
    try:
        LOGDIR.mkdir(parents=True, exist_ok=True)
        with open(LOGDIR / "noturna.log", "a") as f:
            f.write(linha + "\n")
    except OSError:
        pass


def evento(tipo, sev, msg, ref=None):
    try:
        sys.path.insert(0, str(REPO / "tools"))
        from event_log import registrar
        registrar("noturna", tipo, sev, msg, ref=ref)
    except Exception as e:  # noqa: BLE001
        print(f"[evento] aviso: {e}")


def telegram(assunto, texto, enviar=True):
    print(f"--- Telegram: {assunto}\n{texto}\n---")
    if not enviar:
        return False
    try:
        r = subprocess.run([str(Path.home() / ".local/bin/hermes"), "send", "--to", "telegram", "--subject", assunto, "--quiet"],
                           input=texto, text=True, capture_output=True, timeout=120)
        ok = r.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        ok = False
    log(f"telegram {'ok' if ok else 'FALHOU'}: {assunto}")
    return ok


# ---------------- pré-voo ----------------
def drive_livre_mb():
    try:
        r = subprocess.run(["rclone", "about", "gdrive:", "--json"], capture_output=True, text=True, timeout=90)
        return int(json.loads(r.stdout).get("free", 0)) / 1048576
    except Exception:  # noqa: BLE001
        return None


def preflight(con, c):
    pf = {"saldos": {}, "avisos": [], "fonte_saldo": {}}
    try:  # saldo real das APIs (Runpod) → financas.saldo_lido; a view usa a leitura (≤ 3 d) no lugar do calculado (16/11/2026)
        import saldo_lido
        saldo_lido.ler_e_gravar()  # conexão própria: não comita a transação do planejamento
    except Exception as e:  # noqa: BLE001
        log(f"preflight: leitura de saldo pela API falhou ({type(e).__name__}); sigo com o calculado")
    # só fornecedores com alerta ativo (OpenAI API inativa desde 16/11/2026: financas.fornecedor_status)
    for forn, saldo, fonte in con.execute("SELECT fornecedor, saldo, fonte_saldo FROM financas.saldo_pre_pago").fetchall():
        pf["saldos"][forn] = float(saldo)
        pf["fonte_saldo"][forn] = fonte
    r = con.execute("SELECT lido_em, pct_semana, reseta_semana, pct_5h, reseta_5h FROM ops.max_leituras ORDER BY lido_em DESC LIMIT 1").fetchone()
    agora = datetime.now(TZ)
    if r:
        idade_h = (agora - r[0]).total_seconds() / 3600
        reset_passou = bool(r[2] and r[2] <= agora)
        pf["max"] = {"lido_em": r[0].astimezone(TZ).isoformat(timespec="minutes"), "pct_semana": float(r[1]) if r[1] is not None else None,
                     "reseta_semana": r[2].astimezone(TZ).isoformat(timespec="minutes") if r[2] else None, "idade_h": round(idade_h, 1),
                     "reset_passou": reset_passou}
        if reset_passou:
            pf["max"]["pct_semana_efetivo"] = 0.0
        if idade_h > float(c["MAX_LEITURA_VELHA_H"]) and not reset_passou:
            pf["avisos"].append(f"leitura do Max semanal velha ({idade_h:.0f} h, {r[1]}%): sigo com cautela")
    else:
        pf["max"] = None
        pf["avisos"].append("sem leitura do Max semanal (ops.max_leituras): sigo com cautela")
    pf["drive_livre_mb"] = drive_livre_mb()
    st = os.statvfs(Path.home())
    pf["disco_livre_gb"] = round(st.f_bavail * st.f_frsize / 1e9, 1)
    return pf


def cortar(pf, candidatos, c):
    """candidatos em ordem de prioridade → (aprovados, cortes[{canal, motivo}]). Greedy: entra se couber."""
    sald = dict(pf["saldos"])
    aprov, cortes = [], []
    mx = pf.get("max") or {}
    pct = mx.get("pct_semana_efetivo", mx.get("pct_semana"))
    limite_n = len(candidatos)
    if pct is not None and pct >= float(c["MAX_SEMANA_PARAR"]):
        limite_n = 0
    elif pct is not None and pct >= float(c["MAX_SEMANA_CORTE"]):
        limite_n = int(c["MAX_SEMANA_CORTE_N"])
    disco = pf["disco_livre_gb"] - float(c["DISCO_MIN_GB"])
    for cand in candidatos:
        canal = cand["canal"]
        if len(aprov) >= limite_n:
            cortes.append({"canal": canal, "motivo": f"Max semanal em {pct:.0f}% (corte ≥ {c['MAX_SEMANA_CORTE']}%: no máx. {limite_n} vídeo(s))"})
            continue
        if disco < float(c["DISCO_POR_VIDEO_GB"]):
            cortes.append({"canal": canal, "motivo": f"disco local com {pf['disco_livre_gb']:.0f} GB livres"})
            continue
        falta = []
        for forn, v in NECESSIDADE[canal].items():
            folga = float(c[FOLGA_DE[forn]])
            if forn in sald and sald[forn] - v < folga:
                falta.append(f"{forn.replace('Google ', '').split()[0].replace('.ai', '')} com US$ {sald[forn]:.0f}, recarregue")
        if falta:
            cortes.append({"canal": canal, "motivo": "; ".join(falta)})
            continue
        for forn, v in NECESSIDADE[canal].items():
            if forn in sald:
                sald[forn] -= v
        for forn, v in RESERVA_OPCIONAL.get(canal, {}).items():  # sem corte: só avisa que o fallback pago está desligado
            folga = float(c[FOLGA_DE[forn]])
            if forn in sald and sald[forn] - v < folga:
                cand["reserva"] = f"{forn.replace('Google ', '')} US$ {sald[forn]:.2f} (< folga {folga:g}+{v:g}): sem fallback pago, Codex espera o reset"
        disco -= float(c["DISCO_POR_VIDEO_GB"])
        aprov.append(cand)
    return aprov, cortes


# ---------------- pauta ----------------
def item_da_noite(con, canal, noite, excluir=()):
    """Item do backlog para produzir nesta noite: o agendado para ela; senão o 1º agendado/proposto (ordem da nota)."""
    ex = list(excluir) or [0]
    it = B.itens(con, "canal_slug=%s AND status='agendado' AND data_prevista=%s AND NOT (id = ANY(%s))", (canal, noite, ex))
    if not it:
        it = B.itens(con, "canal_slug=%s AND status IN ('agendado','proposto') AND NOT (id = ANY(%s))", (canal, ex))
    return it[0] if it else None


def proximo_planejamento(con, noite):
    """Próxima noite de produção depois de `noite`."""
    return next((noite + timedelta(days=k) for k in range(1, 8) if B.eh_slot(con, noite + timedelta(days=k))), None)


def nome_canal_curto(canal):
    return B.CANAIS[canal]["curto"]


def ramo_do_item(canal, it):
    """Pasta da bíblia do vídeo: tag 'RAMO: <pasta>' no ângulo do backlog (se a pasta existir), senão 'biblia'."""
    m = re.search(r"RAMO:\s*(biblia[\w-]*)", it["angulo"] or "")
    return m.group(1) if m and (REPO / f"canais/{canal}/{m.group(1)}").is_dir() else "biblia"


def gerar_briefs(canal, it, vid_id, numero, pasta, noite, prazo, destino=REF):
    cfgc = B.CANAIS[canal]
    curto = cfgc["curto"]
    pasta_nome = Path(pasta).name
    nnn = f"{numero:03d}"
    base = f"BRIEF-lote-{curto}-{nnn}-{it['slug']}"
    destino.mkdir(parents=True, exist_ok=True)
    principal = destino / f"{base}.md"
    e1, e2 = destino / f"{base}-ETAPA1.md", destino / f"{base}-ETAPA2.md"
    # Ramo da bíblia por vídeo (28/11/2026, Rodrigo): tag "RAMO: <pasta>" no ângulo do backlog (ex.: "RAMO: biblia-ingreso")
    # aponta os briefs e1/e2 para canais/<canal>/<pasta>/ (que herda do padrão o que não define); sem tag = biblia/.
    ramo = ramo_do_item(canal, it)
    biblia = f"canais/{canal}/{ramo}/"
    nota_ramo = ("" if ramo == "biblia" else
                 f"- **Ramo da bíblia deste vídeo: `{biblia}`** (tag `RAMO: {ramo}` no backlog). Leia **primeiro** `{biblia}README.md`: "
                 f"os arquivos do ramo prevalecem sobre `canais/{canal}/biblia/` no que definem (roteiro, título, thumb); o resto "
                 f"(visual, voz, CTAs, políticas, carimbos/SFX) vem de `canais/{canal}/biblia/`. Onde as regras do canal abaixo "
                 f"disserem `biblia/` ou \"hook por anedota\"/\"TODA la historia\", vale o ramo. "
                 f"A pasta do vídeo terá `RAMO.txt` com `{ramo}`: crivos e QA leem esse arquivo e julgam pelo ramo.\n")
    evid ="\n".join(f"  - [{e.get('tipo', '')}] {e.get('fonte', '')}: {e.get('numero', '')} ({e.get('data', '')}) {e.get('link', '')}".rstrip()
                     for e in (it["evidencias"] or []))
    entrega_drive = ("**Não rode `entregar_drive.sh` nem `rclone`.** Deixe tudo em `" + pasta + "/entrega/`: **`entrega/video.mp4` é obrigatório** "
                     "(o render fica em `out/video.mp4`: copie ou faça hardlink `ln out/video.mp4 entrega/video.mp4`), legendas.srt, "
                     "thumb-A/B/C.jpg, thumbnail.jpg, pacote/youtube.txt com os 3 pares título+thumb e o padrão de cada um. A rotina noturna "
                     "(`noturna.py vigia`) sobe ao Drive, confere o tamanho do video.mp4 lá e só então marca entregue; avisa o Rodrigo se faltar espaço. "
                     "Antes da resposta final, confira `ls -l entrega/video.mp4`.")
    txt = f"""# BRIEF lote noturno: {cfgc['nome']} {nnn} — {it['tema']} (noite de {B.fmt_d(noite)}/{noite:%Y}; pode ir ao ar: {B.janela(noite)})
<!-- Gerado por tools/rotinas/noturna.py em {datetime.now(TZ):%d/%m/%Y %H:%M} (noite de {noite:%d/%m}) a partir do backlog vivo
     (youtube.backlog id {it['id']}). Etapas: {e1.name} (Opus) e {e2.name} (Sonnet, --depende-de). -->

Repo `~/workspace/fabrica-youtube`. Leia `~/.claude/CLAUDE.md` (headless), `MAPA.md`, `AGENTS.md`, a **bíblia do canal** `{biblia}` (prevalece), `conhecimento/` (regras gerais, `titulos.md`, `erros-qa.md`, `politicas-youtube.md`) e as skills de etapa. **Tudo em primeiro plano** (Task também). **Não pare por pendência menor: contorne e registre.** Só encerre com tudo pronto, commitado e com push, ou com `BLOQUEIO.md` na pasta do vídeo.

## O vídeo
- Canal `{canal}`. Pasta **já criada**: `{pasta}/`. Linha **já criada** em `youtube.videos`: **id {vid_id}** (número {numero}): use-a (não crie outra), atualize `titulo` com o T1 aprovado e avance `status` a cada etapa até `pronto`.
- Tema (backlog vivo, nota {it['nota']}: demanda {it['demanda']} × encaixe {it['encaixe']} × urgência {it['urgencia']}): **{it['tema']}**.
- Ângulo candidato do backlog (fora da manada; ponto de partida do `ANGULO.md`, que confere com a manada transcrita e escolhe o final): {it['angulo'] or '-'}
- Título candidato (ponto de partida; a **embalagem + crivo** decide): {it['titulo_candidato'] or '-'}
- Evidências da pauta (fonte `{it['fonte'] or 'youtube.backlog'}`):
{evid or '  - (sem evidência registrada)'}
- Riscos: {it['riscos'] or '-'}
- Publicação: o **Rodrigo escolhe o dia** no upload manual (janela sugerida: **{B.janela(noite)}**). **Prazo: tudo pronto até {prazo:%d/%m %H:%M}.**
- Teto em dinheiro do vídeo (etapa 2): **US$ {TETO[canal]}**. Toda geração paga com `--video {vid_id}`.

## Regras do canal
{nota_ramo}{REGRAS_CANAL[canal]}

## Regras gerais do lote noturno
- Outros vídeos rodam antes/depois/em paralelo: `git add` só da sua pasta (+ bíblia do seu canal para aprendizados); **não edite a seção "Backlog vivo" do `backlog.md`** (é gerada pelo `backlog.py`). `index.lock` → espere e tente de novo. `git pull --rebase` antes do push.
- Memória da VPS: nunca grave em `/tmp` (é RAM): use `$TMPDIR` (= `~/cache/tmp`). Render só no Runpod (`tools/render_runpod.sh`, skill `montagem-render`), em partes. Pré-QA visual (`tools/preqa_visual.py`) antes do render.
- **3 pares título+thumb** (A = T1, B = T2, C = T3) para o "Testar e comparar", com **3 thumbs de padrões visuais diferentes** (uma por conceito aprovado no crivo; nunca 3 variações do mesmo: pedido do Rodrigo, 16/11/2026). Sem gancho de próximo vídeo (nunca anuncie o próximo; puxar sessão para vídeo já publicado pode). Pauta proibida: `conhecimento/politicas-youtube.md` e a lista "evitar" da bíblia.
- **Ângulo próprio (Rodrigo, 16/11/2026):** forma modelada dos canais de sucesso, **conteúdo nosso**. Antes da embalagem, `ANGULO.md` (manada transcrita com `tools/manada.py`); no fim do roteiro, `tools/similaridade_roteiro.py` (cópia ≥ 30 reprova) + crivo de ângulo independente (`skills/roteiro/CRIVO-ANGULO.md`, máx. 2 reescritas; reprovado = `BLOQUEIO.md` com "ângulo"). Nunca reescreva/traduza a transcrição da referência; fatos de fontes próprias.
- Embalagem reprovada no crivo (3 rodadas) → `BLOQUEIO.md` na pasta com a palavra "crivo" e **pare**: a rotina noturna põe o próximo tema do backlog na mesma noite.
- **Entrega:** {entrega_drive}
- Custos em `financas.consumo` com o id {vid_id}. Confira saldos antes (outros jobs gastam ao mesmo tempo).
- `git grep` atrás de segredos antes do push. Resposta final curta (pt-BR) conforme a etapa.
"""
    principal.write_text(txt)
    m1 = (REF / "BRIEF-lote-MODELO-ETAPA1.md").read_text()
    m2 = (REF / "BRIEF-lote-MODELO-ETAPA2.md").read_text()

    def sub(m):
        m = re.sub(r"<!--.*?-->\n?", "", m, flags=re.S)
        m = m.replace(f"BRIEF-lote-<canal>-<NNN>-<slug>.md", principal.name)
        m = m.replace("<pasta do vídeo>", pasta)
        m = m.replace("--video <id>", f"--video {vid_id}")
        m = m.replace("canais/<slug>/biblia/", biblia)
        m = m.replace("<com ou sem Drive, conforme o brief do lote>", "sem Drive: deixe em `entrega/` com **`entrega/video.mp4`** (copie/hardlink de `out/video.mp4`); a rotina noturna sobe e confere")
        m = m.replace("Codex com fallback Gemini desde 23/11/2026", "Codex; fallback Gemini só com saldo acima da folga e, no limite de cota, espera o reset (24/11/2026)")
        return m
    hdr = f"<!-- Gerado por tools/rotinas/noturna.py (noite de {noite:%d/%m}); vídeo id {vid_id}, pasta {pasta}, pode ir ao ar: {B.janela(noite)}. -->\n"
    hdr += nota_ramo  # ramo da bíblia (28/11/2026): e1 e e2 também dizem qual pasta de bíblia ler
    e1.write_text(hdr + sub(m1) + f"\n- Pasta e linha em `youtube.videos` (id {vid_id}) **já existem**: o passo 1 completa o `BRIEF.md`, não cria outra linha.\n")
    codex = ""
    if canal in ("historia-ptbr", "dossie-es"):
        codex = ("- **Imagens pelo Codex, uma noite = um vídeo de cada vez (24/11/2026):** use só `tools/img_codex.py` (sem `--ignorar-portao`, "
                 "sem `--fallback-no-limite`). Se ele sair com **código 4** (`CODEX_AGUARDAR`: Codex sem cota de imagem ou portão da noite "
                 "fechado), **não** chame `img_gemini.py`/`img_fal.py`, **não** crie placeholder/imagem preta e **não** fique em loop de "
                 "`sleep`: grave `ETAPA2-PENDENTE.md` na pasta (cenas faltando + horário do reset que ele imprimiu), commit + push do que "
                 "já está pronto e **encerre o turno**. A fila põe o job em `pausado_codex` e o retoma (--resume) no reset/aviso; "
                 "aí continue de onde parou (rode o mesmo comando). Voz pode ser feita antes das imagens.\n")
    e2.write_text(hdr + sub(m2) + f"\n- Prazo: pronto até {prazo:%d/%m %H:%M}. Teto US$ {TETO[canal]}. Entrega: só `entrega/`, com **`entrega/video.mp4`** obrigatório (o render fica em `out/`: `ln out/video.mp4 entrega/video.mp4` ou cópia); a rotina noturna sobe ao Drive e confere o tamanho.\n" + codex)
    return principal, e1, e2


def ordem_imagens(c, canais_noite, tentativa_de=None):
    """Canais da noite na ordem das imagens pelo Codex (ORDEM_IMAGENS); substituto (tentativa 2) vai para o fim."""
    base = [x for x in c["ORDEM_IMAGENS"].split(",") if x]
    o = [x for x in base if x in canais_noite]
    if tentativa_de and tentativa_de in o:
        o.remove(tentativa_de)
        o.append(tentativa_de)
    return o


def enfileirar(con, canal, it, noite, c, dry, tentativa=1, prioridade=3, prazo_hora=None, ordem=None):
    numero = B.proximo_numero(con, canal)
    pasta = f"{B.CANAIS[canal]['videos']}/{B.CANAIS[canal]['pasta_fmt'].format(n=numero, slug=it['slug'])}"
    h, mi = map(int, (prazo_hora or c["PRAZO_HORA"]).split(":"))
    prazo = datetime.combine(noite + timedelta(days=1), datetime.min.time()).replace(hour=h, minute=mi, tzinfo=TZ)
    nome = f"lote-{B.CANAIS[canal]['curto']}-{numero:03d}-{it['slug']}"
    res = {"canal": canal, "tema": it["tema"], "backlog_id": it["id"], "janela": B.janela(noite), "numero": numero, "pasta": pasta,
           "jobs": [f"{nome}-e1", f"{nome}-e2"], "tentativa": tentativa}
    if dry:  # prévia dos briefs (fora da fila e fora de referencias/): referencias/previa-noturna-<noite>/
        prev = REF / f"previa-noturna-{noite:%Y-%m-%d}"
        p, e1, e2 = gerar_briefs(canal, it, "<id na hora>", numero, pasta, noite, prazo, destino=prev)
        res["briefs"] = [str(x.relative_to(REF)) for x in (p, e1, e2)]
        return res
    titulo = it["titulo_candidato"] or it["tema"]
    vid = con.execute("INSERT INTO youtube.videos (canal_slug, numero, titulo, status, pasta, notas, biblia_versao) VALUES (%s,%s,%s,'roteiro',%s,%s,%s) RETURNING id",
                      (canal, numero, titulo, pasta, f"fábrica noturna {noite:%d/%m}: backlog id {it['id']}, pode ir ao ar: {B.janela(noite)}",
                       "v2" if canal == "historia-ptbr" else None)).fetchone()[0]
    (REPO / pasta).mkdir(parents=True, exist_ok=True)
    ramo = ramo_do_item(canal, it)
    if ramo != "biblia":  # 28/11/2026: skills/crivos/QA leem <pasta do vídeo>/RAMO.txt para achar a bíblia do vídeo
        (REPO / pasta / "RAMO.txt").write_text(ramo + "\n")
    p, e1, e2 = gerar_briefs(canal, it, vid, numero, pasta, noite, prazo)
    res["briefs"] = [p.name, e1.name, e2.name]
    res["video_id"] = vid
    pz = f"{prazo:%Y-%m-%d %H:%M}"
    for args in ([f"{nome}-e1", str(e1), "--modelo", "opus", "--prioridade", str(prioridade), "--prazo", pz],
                 [f"{nome}-e2", str(e2), "--modelo", "sonnet", "--prioridade", str(prioridade + 1), "--prazo", pz, "--depende-de", f"{nome}-e1"]):
        r = subprocess.run([str(FILA), "add", *args], capture_output=True, text=True)
        log(f"fila add {args[0]}: {(r.stdout or r.stderr).strip()}")
    B.mudar(con, it["id"], f"produção noturna {B.fmt_d(noite)} (tentativa {tentativa}); pode ir ao ar: {B.janela(noite)}",
            status="em_producao", data_prevista=noite, video_id=vid, pasta=pasta)
    con.execute("INSERT INTO youtube.producao_noturna (noite, canal_slug, tentativa, backlog_id, video_id, job_e1, job_e2) "
                "VALUES (%s,%s,%s,%s,%s,%s,%s) ON CONFLICT (noite, canal_slug, tentativa) DO NOTHING",
                (noite, canal, tentativa, it["id"], vid, f"{nome}-e1", f"{nome}-e2"))
    if ordem and canal in ordem:  # registro da noite para o portão das imagens (tools/codex_janela.py)
        try:
            CJ.gravar_noite(noite, ordem, {canal: {"video": vid, "e1": f"{nome}-e1", "e2": f"{nome}-e2", "pasta": pasta,
                                                   "prazo": pz, "tentativa": tentativa}})
        except Exception as e:  # noqa: BLE001
            log(f"aviso: registro da noite (portão Codex) falhou: {e}")
    return res


def planejar(a):
    c = cfg()
    noite = date.fromisoformat(a.noite) if a.noite else B.hoje()
    canais = [x for x in c["CANAIS"].split(",") if x] if not a.canal else [a.canal]
    if noite < date.fromisoformat(c["INICIO"]) and not a.forcar:
        log(f"noite {noite:%d/%m}: antes do início da fábrica noturna ({c['INICIO']}); nada a fazer")
        return
    con = B.conectar(autocommit=False)
    try:
        if not B.eh_slot(con, noite) and not a.forcar:
            log(f"noite {B.fmt_d(noite)}: não é noite de produção (só sáb, dom, seg e ter); nada a fazer")
            con.rollback() if a.dry_run else con.commit()
            return
        B.sync(con)
        B.agendar(con, ref=noite)
        pf = preflight(con, c)
        cands, sem = [], []
        for canal in canais:
            if not B.eh_slot(con, noite, canal) and not a.forcar:   # 28/11/2026: noites por canal (Em Relevo só sáb/ter)
                sem.append({"canal": canal, "motivo": "não é noite de produção deste canal"})
                continue
            if con.execute("SELECT 1 FROM youtube.producao_noturna WHERE noite=%s AND canal_slug=%s", (noite, canal)).fetchone():
                sem.append({"canal": canal, "motivo": "já enfileirado nesta noite"})
                continue
            it = item_da_noite(con, canal, noite)
            if not it:
                sem.append({"canal": canal, "motivo": "backlog vazio (rode a rotina backlog)"})
            else:
                cands.append({"canal": canal, "item": it})
        aprov, cortes = cortar(pf, cands, c)
        ordem = ordem_imagens(c, [x["canal"] for x in aprov])
        if len(ordem) < 2:
            ordem = []  # só um canal Codex na noite: começa direto, sem portão
        pos = {k: i for i, k in enumerate(ordem)}
        aprov.sort(key=lambda x: pos.get(x["canal"], -1))  # Dossier antes (prioridade menor) quando os dois produzem
        feitos = []
        for i, x in enumerate(aprov):
            seg = bool(ordem) and pos.get(x["canal"], 0) > 0
            f = enfileirar(con, x["canal"], x["item"], noite, c, a.dry_run, prioridade=3 + 2 * i,
                           prazo_hora=c["PRAZO_HORA_2"] if seg else c["PRAZO_HORA"], ordem=ordem or None)
            f["segundo"], f["reserva"] = seg, x.get("reserva")
            f["prazo"] = c["PRAZO_HORA_2"] if seg else c["PRAZO_HORA"]
            feitos.append(f)
        prox = proximo_planejamento(con, noite)
        for x in cortes:
            cc = next(k for k in cands if k["canal"] == x["canal"])
            x.update({"tema": cc["item"]["tema"]})
            # motivo datado (16/11/2026): o resumo da manhã não pode parecer pré-voo de agora (o de 16/11 disse "disco 24 GB" já com 54 GB)
            obs = (f"adiado no planejamento de {B.fmt_d(noite)} 20:00 por {x['motivo']}"
                   + (f"; volta à pauta no planejamento de {B.fmt_d(prox)} 20:00" if prox else ""))
            if not a.dry_run:
                con.execute("INSERT INTO youtube.producao_noturna (noite, canal_slug, backlog_id, status, obs) VALUES (%s,%s,%s,'adiado',%s) "
                            "ON CONFLICT DO NOTHING", (noite, x["canal"], cc["item"]["id"], obs))
        if not a.dry_run:
            con.execute("INSERT INTO youtube.noites (noite, preflight, cortes) VALUES (%s,%s,%s) ON CONFLICT (noite) DO UPDATE SET preflight=EXCLUDED.preflight, "
                        "cortes=youtube.noites.cortes || EXCLUDED.cortes", (noite, Jsonb(pf), Jsonb(cortes)))
        # relatório
        L = [f"Fábrica noturna {B.fmt_d(noite)} (pode ir ao ar: {B.janela(noite)}) ({'DRY-RUN, nada enfileirado' if a.dry_run else 'enfileirado'})", "",
             "Pré-voo: " + ", ".join(f"{k} US$ {v:.2f}" + (" (API)" if pf.get("fonte_saldo", {}).get(k) == "api" else "")
                                     for k, v in pf["saldos"].items() if k in ("fal.ai", "Fish Audio", "Runpod", "Google Gemini API"))
             + ((f"; Max semanal {pf['max']['pct_semana']}% (lido {datetime.fromisoformat(pf['max']['lido_em']):%d/%m %H:%M}, {pf['max']['idade_h']:.0f} h"
                 + (", reset já passou" if pf['max'].get('reset_passou') else "") + ")") if pf.get("max") else "; Max semanal sem leitura")
             + ((f"; Drive {pf['drive_livre_mb'] / 1024:.1f} GB livres") if pf["drive_livre_mb"] is not None else "; Drive: não consegui ler"),
             f"Disco local {pf['disco_livre_gb']:.0f} GB livres." + (" Avisos: " + " | ".join(pf["avisos"]) if pf["avisos"] else ""), ""]
        for f in feitos:
            L.append(f"+ {f['canal']}: {f['tema']} → pode ir ao ar: {f['janela']} · pasta {f['pasta']} · jobs {', '.join(f['jobs'])} · prazo {f['prazo']}")
            L.append(f"    briefs: {', '.join(f['briefs'])}")
            if f.get("reserva"):
                L.append(f"    reserva opcional: {f['reserva']}")
        if feitos:
            L += previsao_imagens(con, noite, c, ordem, feitos)
        for x in cortes:
            L.append(f"- {x['canal']}: ADIADO {x['tema']}: {x['motivo']}")
        for x in sem:
            L.append(f"· {x['canal']}: nada a produzir ({x['motivo']})")
        rel = "\n".join(L)
        print(rel)
        if a.dry_run:
            con.rollback()
        else:
            con.commit()
            log(f"planejar {noite:%d/%m}: {len(feitos)} enfileirado(s), {len(cortes)} adiado(s)")
            for f in feitos:
                evento("noturna_enfileirado", "info", f"{f['canal']} {f['tema']} (noite {noite}, ao ar: {f['janela']})", ref=f["jobs"][0])
            if cortes or pf["avisos"]:
                msg = [f"Noite {B.fmt_d(noite)}: {len(feitos)} vídeo(s) na fila (pode ir ao ar: {B.janela(noite)})."]
                msg += [f"⚠ {x['canal']}: {x['tema']} adiado: {x['motivo']}." for x in cortes]
                msg += [f"⚠ {w}" for w in pf["avisos"]]
                if pf["drive_livre_mb"] is not None and pf["drive_livre_mb"] < 1500:
                    msg.append(f"⚠ Drive com {pf['drive_livre_mb'] / 1024:.1f} GB: os vídeos ficam na fila de entrega se não couberem.")
                telegram(f"[fábrica] noite {noite:%d/%m}", "\n".join(msg), not a.sem_telegram)
            # espelho do backlog nos backlog.md (commit pela rotina diária/git-diario)
            for canal in B.CANAIS:
                with B.conectar() as c2:
                    B.gerar_md(c2, canal)
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def _mediana_e1(con, canal):
    r = con.execute("SELECT percentile_cont(0.5) WITHIN GROUP (ORDER BY duracao_seg) FROM ops.fila_jobs WHERE nome LIKE %s "
                    "AND status='concluido' AND duracao_seg > 0", (f"lote-{B.CANAIS[canal]['curto']}-%-e1%",)).fetchone()
    return float(r[0]) / 60 if r and r[0] else 75.0


def previsao_imagens(con, noite, c, ordem, feitos):
    """Horários previstos das imagens (dry-run e relatório do planejar)."""
    ini = datetime.combine(noite, datetime.min.time()).replace(hour=20, tzinfo=TZ)
    n, spi, voz = int(c["IMGS_POR_VIDEO"]), float(c["SEG_POR_IMG"]), float(c["VOZ_MIN"])
    L = ["", "Imagens pelo Codex (24/11/2026: um vídeo de cada vez):"]
    if not ordem:
        f = feitos[0]
        L.append(f"  só {f['canal']} usa o Codex nesta noite: começa direto (~{ini + timedelta(minutes=_mediana_e1(con, f['canal']) + voz):%H:%M}).")
        return L
    p1, p2 = ordem[0], ordem[1]
    i1 = ini + timedelta(minutes=_mediana_e1(con, p1) + voz)
    f1 = i1 + timedelta(seconds=n * spi)
    e1_2 = ini + timedelta(minutes=_mediana_e1(con, p2))
    i2 = max(f1, e1_2) + timedelta(minutes=3 + voz)  # tick da fila + voz do 2º antes das imagens
    cap = min(CJ.CAPACIDADE_MEDIDA)
    reset = i1 + timedelta(hours=CJ.JANELA_H)
    L.append(f"  20:00 etapas 1 juntas → {p1} imagens ~{i1:%H:%M}–{f1:%H:%M} (~{n} imagens) → aviso \"pode seguir\" → "
             f"{p2} e2 sobe ~{max(f1, e1_2) + timedelta(minutes=3):%H:%M}, imagens ~{i2:%H:%M}.")
    L.append(f"  Fallbacks do aviso: {p1} falhou/travou ({CJ.TRAVADO_MIN} min sem imagem), reset da janela, {CJ.LIBERA_SEM_AVISO} sem {p1} ter começado.")
    if 2 * n > cap:
        L.append(f"  ⚠ Cota medida do Codex: {min(CJ.CAPACIDADE_MEDIDA)}–{max(CJ.CAPACIDADE_MEDIDA)} imagens por janela de {CJ.JANELA_H:g} h "
                 f"(conta da 1ª imagem). 2 vídeos ≈ {2 * n} imagens: o {p2} deve bater no 429 depois de ~{max(cap - n, 0)}–"
                 f"{max(max(CJ.CAPACIDADE_MEDIDA) - n, 0)} imagens e esperar o reset (~{B.fmt_d(reset.date())} {reset:%H:%M}); depois do prazo "
                 f"{c['PRAZO_HORA_2']}, fica em pausado_codex (fila.sh retomar).")
    return L


# ---------------- vigia ----------------
def ler(p):
    try:
        return Path(p).read_text(errors="replace")
    except OSError:
        return ""


def status_job(con, nome):
    r = con.execute("SELECT status FROM ops.fila_jobs WHERE nome=%s", (nome,)).fetchone() if nome else None
    return r[0] if r else None


def _publicado(con, video_id):
    v = con.execute("SELECT status, youtube_id FROM youtube.videos WHERE id=%s", (video_id,)).fetchone() if video_id else None
    return bool(v and (v[1] or v[0] == "publicado"))


def entregar(con, row, canal, pasta, enviar_tg):
    """Sobe <pasta>/entrega ao Drive com conferência (entrega_drive.py, 08/12/2026).
    Só marca 'entregue' com video.mp4 no Drive do mesmo tamanho do local (ou vídeo já publicado / já no Drive).
    Devolve 'entregue' | 'sem_espaco' | 'erro'."""
    item = Path(pasta).name
    est, motivo = ED.entregar(canal, pasta, publicado=_publicado(con, row["video_id"]))
    st = {"entregue": "entregue", "publicado": "entregue", "sem_espaco": "sem_espaco"}.get(est, "erro")
    con.execute("UPDATE youtube.producao_noturna SET entrega=%s, entregue_em=CASE WHEN %s='entregue' THEN coalesce(entregue_em, now()) END, "
                "obs=%s, atualizado_em=now() WHERE id=%s", (st, st, f"entrega: {est}: {motivo}"[:500], row["id"]))
    log(f"entrega {canal}/{item}: {st} ({est}: {motivo})")
    if st == "sem_espaco" and not row["avisado_em"]:
        telegram("[fábrica] Drive sem espaço", f"{B.CANAIS[canal]['nome']} {item} pronto, mas o Drive não tem espaço: ficou na fila de entrega "
                 f"({pasta}/entrega). Libere espaço (pastas vazias = já subiu) e eu tento de novo sozinho.", enviar_tg)
        con.execute("UPDATE youtube.producao_noturna SET avisado_em=now() WHERE id=%s", (row["id"],))
    return st


ESTADO_AVULSOS = Path.home() / ".local/state/fabrica/entregas-drive.json"


def avulsos_candidatos(con, c, agora):
    """Vídeos prontos fora do lote da noite (job manual/retomada, ou linha da noturna que não ficou 'pronto', ex.: 023).
    Critério (o mais seguro): youtube.videos status 'pronto', sem youtube_id, criado desde ENTREGA_DESDE; nenhuma linha da
    noturna 'pronto' para ele (essas o laço principal entrega); pasta com QA.md, sem BLOQUEIO.md/ETAPA2-PENDENTE.md; e
    video.mp4 (entrega/ ou out/) parado há >= ENTREGA_MP4_MIN minutos (job já terminou de gravar)."""
    rows = con.execute("""SELECT v.id, v.canal_slug, v.pasta FROM youtube.videos v
                          WHERE v.status='pronto' AND v.youtube_id IS NULL AND v.pasta IS NOT NULL AND v.criado_em >= %s::date
                            AND NOT EXISTS (SELECT 1 FROM youtube.producao_noturna p WHERE p.video_id=v.id AND p.status='pronto')
                          ORDER BY v.id""", (c["ENTREGA_DESDE"],)).fetchall()
    out = []
    for vid, canal, pasta in rows:
        pdir = REPO / pasta
        if not (pdir / "QA.md").exists() or (pdir / "BLOQUEIO.md").exists() or (pdir / "ETAPA2-PENDENTE.md").exists():
            continue
        mp4 = ED.mp4_local(pdir, preparar=False)
        if not mp4 or agora.timestamp() - mp4.stat().st_mtime < int(c["ENTREGA_MP4_MIN"]) * 60:
            continue
        out.append((vid, canal, pasta, mp4.stat().st_size))
    return out


def entregar_avulsos(con, c, agora, dry=False):
    """Entrega os avulsos; estado em ~/.local/state/fabrica/entregas-drive.json (não re-checa o Drive do que já foi
    entregue com o mesmo tamanho; erro/sem espaço tenta de novo a cada 60 min)."""
    try:
        est = json.loads(ESTADO_AVULSOS.read_text())
    except (OSError, ValueError):
        est = {}
    feitos = []
    for vid, canal, pasta, tam in avulsos_candidatos(con, c, agora):
        e = est.get(pasta) or {}
        if e.get("estado") in ("entregue", "publicado") and e.get("bytes") == tam:
            continue
        if e.get("estado") and e.get("em") and agora.timestamp() - e["em"] < 3600:
            continue
        st, motivo = ED.entregar(canal, pasta, publicado=_publicado(con, vid), dry_run=dry)
        feitos.append((pasta, st, motivo))
        log(f"entrega avulsa{' (dry-run)' if dry else ''} {canal}/{Path(pasta).name} (video {vid}): {st} ({motivo})")
        if dry:
            continue
        est[pasta] = {"estado": st, "motivo": motivo, "bytes": tam, "em": agora.timestamp(), "video_id": vid}
        if st in ("erro", "sem_espaco"):
            evento("entrega_drive_avulsa", "aviso", f"{canal} {Path(pasta).name}: {st}: {motivo}"[:300])
    if feitos and not dry:
        ESTADO_AVULSOS.parent.mkdir(parents=True, exist_ok=True)
        ESTADO_AVULSOS.write_text(json.dumps(est, ensure_ascii=False, indent=1))
    return feitos


def vigia(a):
    c = cfg()
    lock = open(Path(os.environ.get("TMPDIR", Path.home() / "cache/tmp")) / "fabrica-noturna-vigia.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("outra vigia em andamento")
        return
    enviar = not a.sem_telegram
    with B.conectar() as con:
        B.sync(con)
        cur = con.execute("SELECT * FROM youtube.producao_noturna WHERE status='enfileirado' OR (status='pronto' AND entrega IS DISTINCT FROM 'entregue') ORDER BY id")
        names = [d.name for d in cur.description]
        rows = [dict(zip(names, r)) for r in cur.fetchall()]
        agora = datetime.now(TZ)
        for row in rows:
            canal = row["canal_slug"]
            it = B.itens(con, "id=%s", (row["backlog_id"],))[0] if row["backlog_id"] else None
            pasta = it["pasta"] if it else None
            if not pasta:
                continue
            s1, s2 = status_job(con, row["job_e1"]), status_job(con, row["job_e2"])
            pdir = REPO / pasta
            bloq = ler(pdir / "BLOQUEIO.md")
            if row["status"] == "enfileirado":
                e1_fim = s1 in ("concluido", "bloqueado", "falhou")
                if e1_fim and bloq and not (pdir / "ETAPA1-PRONTA.md").exists() and re.search(r"crivo|embalagem", bloq, re.I):
                    # embalagem reprovada: descarta e põe o próximo tema na mesma noite (1×)
                    con.execute("UPDATE youtube.producao_noturna SET status='embalagem_reprovada', obs=%s, atualizado_em=now() WHERE id=%s",
                                ("BLOQUEIO.md do crivo", row["id"]))
                    if s2 == "fila":
                        subprocess.run([str(FILA), "cancel", row["job_e2"]], capture_output=True)
                    con.execute("UPDATE youtube.videos SET status='arquivado', notas=coalesce(notas,'')||' | embalagem reprovada no crivo (noite)', atualizado_em=now() WHERE id=%s",
                                (row["video_id"],))
                    B.mudar(con, it["id"], f"embalagem reprovada no crivo (noite {row['noite']:%d/%m}); ver {pasta}/BLOQUEIO.md",
                            status="descartado", data_prevista=None)
                    evento("noturna_embalagem_reprovada", "aviso", f"{canal} {it['tema']}", ref=row["job_e1"])
                    h, mi = map(int, c["LIMITE_SUBSTITUTO"].split(":"))
                    limite = datetime.combine(row["noite"] + timedelta(days=1), datetime.min.time()).replace(hour=h, minute=mi, tzinfo=TZ)
                    if row["tentativa"] == 1 and agora < limite:
                        tentados = [r[0] for r in con.execute("SELECT backlog_id FROM youtube.producao_noturna WHERE noite=%s AND canal_slug=%s", (row["noite"], canal)).fetchall()]
                        B.agendar(con, canal, ref=row["noite"])
                        novo = item_da_noite(con, canal, row["noite"], excluir=tentados)
                        if novo:
                            nd = CJ._ler(CJ.arq_noite(row["noite"]))
                            ordem = ordem_imagens(c, nd.get("ordem") or [], tentativa_de=canal) if nd.get("ordem") else None
                            seg = bool(ordem) and ordem[-1] == canal
                            f = enfileirar(con, canal, novo, row["noite"], c, False, tentativa=2, prioridade=2,
                                           prazo_hora=c["PRAZO_HORA_2"] if seg else c["PRAZO_HORA"], ordem=ordem)
                            log(f"vigia: {canal} embalagem reprovada ({it['tema']}) → substituto {novo['tema']} ({', '.join(f['jobs'])})")
                            telegram("[fábrica] embalagem reprovada", f"{B.CANAIS[canal]['nome']}: o crivo reprovou \"{it['tema']}\"; entrou \"{novo['tema']}\" na mesma noite.", enviar)
                        else:
                            log(f"vigia: {canal} embalagem reprovada e backlog sem substituto")
                    else:
                        log(f"vigia: {canal} embalagem reprovada ({it['tema']}); sem substituto (tentativa {row['tentativa']}, limite {c['LIMITE_SUBSTITUTO']})")
                    continue
                if s1 in ("bloqueado", "falhou", "cancelado"):
                    if s2 == "fila":
                        subprocess.run([str(FILA), "cancel", row["job_e2"]], capture_output=True)
                    con.execute("UPDATE youtube.producao_noturna SET status=%s, obs=%s, atualizado_em=now() WHERE id=%s",
                                ("bloqueado" if s1 == "bloqueado" else ("cancelado" if s1 == "cancelado" else "falhou"), f"e1 {s1}" + (": " + bloq[:200] if bloq else ""), row["id"]))
                    continue
                if s2 in ("bloqueado", "falhou", "cancelado"):
                    con.execute("UPDATE youtube.producao_noturna SET status=%s, obs=%s, atualizado_em=now() WHERE id=%s",
                                ("bloqueado" if s2 == "bloqueado" else ("cancelado" if s2 == "cancelado" else "falhou"), f"e2 {s2}" + (": " + bloq[:200] if bloq else ""), row["id"]))
                    continue
                vst = con.execute("SELECT status FROM youtube.videos WHERE id=%s", (row["video_id"],)).fetchone()
                pronto = s2 == "concluido" and ((vst and vst[0] in ("pronto", "publicado")) or (pdir / "entrega").is_dir())
                if pronto:
                    con.execute("UPDATE youtube.producao_noturna SET status='pronto', entrega='pendente', atualizado_em=now() WHERE id=%s", (row["id"],))
                    if it["status"] == "em_producao":
                        B.mudar(con, it["id"], "vídeo pronto (produção noturna)", status="pronto")
                    row["status"], row["entrega"] = "pronto", "pendente"
                elif s2 == "concluido" and bloq:
                    con.execute("UPDATE youtube.producao_noturna SET status='bloqueado', obs=%s, atualizado_em=now() WHERE id=%s", ("e2: " + bloq[:200], row["id"]))
                    continue
            if row["status"] == "pronto" and row["entrega"] != "entregue":
                # sem espaço: tenta de novo a cada 60 min
                if row["entrega"] in ("sem_espaco", "erro") and row["atualizado_em"] and agora - row["atualizado_em"] < timedelta(minutes=60):
                    continue
                entregar(con, row, canal, pasta, enviar)
        # vídeos prontos fora do lote da noite (job manual/retomada): 08/12/2026
        try:
            entregar_avulsos(con, c, agora)
        except Exception as e:  # noqa: BLE001
            log(f"vigia: entrega avulsa falhou ({e})")


# ---------------- manhã ----------------
def titulo_aprovado(pasta, fallback):
    for nome in ("ETAPA1-PRONTA.md", "EMBALAGEM.md"):
        t = ler(REPO / pasta / nome)
        m = re.search(r"T1[^\n]{0,40}?[\"“«]([^\"”»\n]{8,140})[\"”»]", t)
        if m:
            return m.group(1).strip()
    return fallback


def manha(a):
    noite = date.fromisoformat(a.noite) if a.noite else B.hoje() - timedelta(days=1)
    if not a.dry_run:
        try:
            vigia(argparse.Namespace(sem_telegram=a.sem_telegram))
        except Exception as e:  # noqa: BLE001
            log(f"manha: vigia falhou ({e})")
    with B.conectar() as con:
        cur = con.execute("SELECT * FROM youtube.producao_noturna WHERE noite=%s ORDER BY canal_slug, tentativa", (noite,))
        names = [d.name for d in cur.description]
        rows = [dict(zip(names, r)) for r in cur.fetchall()]
        nt = con.execute("SELECT cortes FROM youtube.noites WHERE noite=%s", (noite,)).fetchone()
        if not rows and not (nt and nt[0]):
            print(f"noite {noite:%d/%m}: sem produção registrada; nada a mandar")
            return
        L = [f"Fábrica noturna {noite:%d/%m} → manhã {noite + timedelta(days=1):%d/%m}"]
        total_usd = total_eq = 0.0
        icone = {"pronto": "✅", "enfileirado": "⏳", "embalagem_reprovada": "♻", "bloqueado": "⛔", "falhou": "❌", "adiado": "⏸", "cancelado": "✖"}
        for r in rows:
            it = B.itens(con, "id=%s", (r["backlog_id"],))[0] if r["backlog_id"] else None
            nome = B.CANAIS[r["canal_slug"]]["nome"]
            tema = it["tema"] if it else "?"
            if r["status"] == "adiado":
                obs = r["obs"] or "?"
                if "planejamento" not in obs:  # registros antigos (antes de 16/11/2026) sem data
                    obs = f"adiado no planejamento de {B.fmt_d(noite)} 20:00 por {obs}"
                if "disco" in obs:  # mostra o disco de agora para não confundir com o da noite
                    st = os.statvfs(Path.home())
                    obs += f"; disco agora: {st.f_bavail * st.f_frsize / 1e9:.0f} GB livres"
                L.append(f"{icone['adiado']} {nome}: {tema}: {obs}")
                continue
            vt = con.execute("SELECT titulo FROM youtube.videos WHERE id=%s", (r["video_id"],)).fetchone() if r["video_id"] else None
            tit = titulo_aprovado(it["pasta"], vt[0] if vt else tema) if it and it["pasta"] else tema
            usd = float(con.execute("SELECT COALESCE(sum(custo),0) FROM financas.consumo WHERE ref_id=%s", (r["video_id"],)).fetchone()[0]) if r["video_id"] else 0
            eq = float(con.execute("SELECT COALESCE(sum(custo_equivalente_usd),0) FROM ops.fila_jobs WHERE nome IN (%s,%s)", (r["job_e1"], r["job_e2"])).fetchone()[0])
            total_usd += usd
            total_eq += eq
            if r["status"] == "pronto":
                drive = {"entregue": f"Drive: Youtube/{nome}/{Path(it['pasta']).name}", "sem_espaco": "Drive SEM ESPAÇO (fila de entrega)",
                         "pendente": "Drive: subindo", "erro": "Drive: erro na entrega (tento de novo)"}.get(r["entrega"], "Drive: ?")
                L.append(f"{icone['pronto']} {nome}: \"{tit}\" · pode ir ao ar: {B.janela(r['noite'])} · {drive} · US$ {usd:.2f}")
            elif r["status"] == "embalagem_reprovada":
                L.append(f"{icone['embalagem_reprovada']} {nome}: crivo reprovou \"{tema}\" (substituto abaixo, se houver)")
            else:
                s1, s2 = status_job(con, r["job_e1"]), status_job(con, r["job_e2"])
                det = r["obs"] or f"e1 {s1}, e2 {s2}"
                nd = CJ._ler(CJ.arq_noite(r["noite"]))
                ordem = nd.get("ordem") or []
                pz = ((nd.get("videos") or {}).get(r["canal_slug"]) or {}).get("prazo")
                if s2 == "pausado_codex":
                    oj = con.execute("SELECT obs FROM ops.fila_jobs WHERE nome=%s", (r["job_e2"],)).fetchone()
                    L.append(f"⏸ {nome}: {tema} · imagens esperando o Codex ({(oj[0] if oj else '')[:110]}) · pode ir ao ar: {B.janela(r['noite'])}")
                elif r["status"] == "enfileirado" and len(ordem) > 1 and r["canal_slug"] == ordem[-1] and pz \
                        and datetime.now(TZ) < datetime.fromisoformat(pz + ":00-03:00"):
                    L.append(f"⏳ {nome}: {tema} · em produção, 2º da noite (imagens depois do {B.CANAIS[ordem[0]]['nome']}), "
                             f"prazo {pz[-5:]} ({det[:80]}) · pode ir ao ar: {B.janela(r['noite'])}")
                else:
                    L.append(f"{icone.get(r['status'], '?')} {nome}: {tema} · {r['status']} ({det[:120]}) · pode ir ao ar: {B.janela(r['noite'])}")
        L.append(f"Custo da noite: US$ {total_usd:.2f} pago" + (f" · Max ~US$ {total_eq:.0f} equivalente" if total_eq else ""))
        txt = "\n".join(L)
        if a.dry_run:
            print(txt)
            return
        con.execute("UPDATE youtube.noites SET resumo_manha=%s, manha_em=now() WHERE noite=%s", (txt, noite))
        telegram(f"[fábrica] manhã {noite + timedelta(days=1):%d/%m}", txt, not a.sem_telegram)
        for canal in B.CANAIS:
            B.gerar_md(con, canal)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="c", required=True)
    p = sp.add_parser("planejar"); p.add_argument("--noite"); p.add_argument("--dry-run", action="store_true")
    p.add_argument("--forcar", action="store_true", help="roda mesmo fora das noites de produção (sáb/dom/seg/ter) ou antes do INICIO"); p.add_argument("--sem-telegram", action="store_true")
    p.add_argument("--canal")
    p = sp.add_parser("vigia"); p.add_argument("--sem-telegram", action="store_true")
    p = sp.add_parser("manha"); p.add_argument("--noite"); p.add_argument("--sem-telegram", action="store_true"); p.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    {"planejar": planejar, "vigia": vigia, "manha": manha}[a.c](a)


if __name__ == "__main__":
    main()
