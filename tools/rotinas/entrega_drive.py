#!/usr/bin/env python3
"""Entrega de vídeo pronto no Drive com conferência (08/12/2026).

Por que existe: até 07/12 o vigia chamava tools/entregar_drive.sh e marcava "entregue" só pelo rc 0. Como os jobs
deixavam o render em out/video.mp4 e entrega/ só com thumbs/srt/pacote, o rclone subia a pasta sem o vídeo, saía com
rc 0 e o resumo da manhã dizia "✅ Drive" (022, 024, Em Relevo 010). Vídeo de job manual/retomada (023) nem era olhado.

Regra (uma função, usada pelo vigia da noturna e pela CLI):
  1. Vídeo já publicado (youtube.videos com youtube_id ou status publicado) → 'publicado': não reenvia nada.
  2. Drive: lista gdrive:Youtube/<nome do canal>/<NNN-slug>/.
     - video.mp4 lá e (sem mp4 local ou mesmo tamanho em bytes) → 'entregue' (não reenvia).
     - pasta existe e está vazia → 'publicado' (o Rodrigo esvazia a pasta depois de publicar): não reenvia.
  3. mp4 local: entrega/video.mp4; se faltar e houver out/video.mp4, hardlink (ou cópia) para entrega/.
     Sem mp4 em nenhum dos dois → 'sem_video' (não está pronto; nunca marca entregue).
  4. Sobe com tools/entregar_drive.sh (rc 3 = 'sem_espaco') e confere com rclone lsjson que video.mp4 está no destino
     com o MESMO tamanho em bytes do local → 'entregue'; senão 'erro' com o motivo.

Uso (CLI, só diagnóstico ou entrega avulsa):
  entrega_drive.py <canal_slug> <NNN-slug> [--dry-run]   # --dry-run: só diz o que faria (não copia nem sobe)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ENV = dict(os.environ, PATH=f"{Path.home()}/.local/bin:" + os.environ.get("PATH", ""))
RCLONE_TIMEOUT = 180


def nome_canal(canal):
    """Mesmo campo que o entregar_drive.sh usa (nome: do canal.yaml, sem comentário)."""
    for ln in (REPO / "canais" / canal / "canal.yaml").read_text().splitlines():
        m = re.match(r"^nome:\s*([^#]*[^#\s])", ln)
        if m:
            return m.group(1).strip().strip('"').strip("'")
    raise ValueError(f"sem 'nome:' em canais/{canal}/canal.yaml")


def _rclone_json(args, rodar=subprocess.run):
    r = rodar(["rclone", "lsjson", *args], capture_output=True, text=True, timeout=RCLONE_TIMEOUT, env=ENV)
    if r.returncode != 0:
        raise RuntimeError(f"rclone lsjson rc {r.returncode}: {(r.stderr or '').strip()[-200:]}")
    return json.loads(r.stdout or "[]")


def resolver_raiz(canal, item=None, rodar=subprocess.run):
    """ID da pasta do canal em gdrive:Youtube (ou None se ela de fato não existe). 08/12/2026.

    Por quê: o Drive tem pasta chamada `"Come Again?"` (com aspas) e o rclone não acha esse nome por caminho
    (lsl/lsjson dão 'directory not found'; o copy cria pasta duplicada). Então lista o pai (Youtube), casa o nome
    (com ou sem aspas) e endereça por --drive-root-folder-id. Havendo pastas homônimas, usa a que já tem `item`;
    senão a primeira. Falha ao listar o pai levanta RuntimeError (nunca vira "pasta inexistente")."""
    nome = nome_canal(canal)
    cands = [d for d in _rclone_json(["gdrive:Youtube", "--dirs-only", "--max-depth", "1"], rodar)
             if d["Name"] in (nome, f'"{nome}"')]
    if not cands:
        return None
    if item and len(cands) > 1:
        for d in cands:
            sub = _rclone_json(["gdrive:", "--drive-root-folder-id", d["ID"], "--dirs-only", "--max-depth", "1"], rodar)
            if any(x["Name"] == item for x in sub):
                return d["ID"]
    return cands[0]["ID"]


def destino(canal, item, raiz=None):
    """(destino rclone, flags extras). Com ID da pasta do canal: gdrive:<item> + --drive-root-folder-id."""
    if raiz:
        return f"gdrive:{item}", ["--drive-root-folder-id", raiz]
    return f"gdrive:Youtube/{nome_canal(canal)}/{item}", []


def listar_drive(dest, rodar=subprocess.run, flags=(), raiz_ausente=False):
    """Devolve (existe, {nome: tamanho}, {nome: ocorrências}). Levanta RuntimeError se o rclone falhar.
    raiz_ausente: a pasta do canal não existe (listagem do pai foi autoritativa) → (False, {}, {}).
    'directory not found' só vale como "pasta inexistente" para a pasta do vídeo sob a raiz resolvida."""
    if raiz_ausente:
        return False, {}, {}
    r = rodar(["rclone", "lsjson", dest, *flags, "--max-depth", "1", "--files-only"], capture_output=True, text=True,
              timeout=RCLONE_TIMEOUT, env=ENV)
    if r.returncode == 3 or "directory not found" in (r.stderr or ""):
        return False, {}, {}
    if r.returncode != 0:
        raise RuntimeError(f"rclone lsjson rc {r.returncode}: {(r.stderr or '').strip()[-200:]}")
    itens = json.loads(r.stdout or "[]")
    conta = {}
    for f in itens:
        conta[f["Name"]] = conta.get(f["Name"], 0) + 1
    return True, {f["Name"]: int(f["Size"]) for f in itens}, conta


def mp4_local(pdir, preparar=True):
    """Garante entrega/video.mp4 (hardlink ou cópia de out/video.mp4). Devolve o Path ou None."""
    ent, out = pdir / "entrega" / "video.mp4", pdir / "out" / "video.mp4"
    if ent.is_file() and ent.stat().st_size > 0:
        return ent
    if not (out.is_file() and out.stat().st_size > 0):
        return None
    if not preparar:
        return out
    ent.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.link(out, ent)
    except OSError:
        shutil.copy2(out, ent)
    return ent


def entregar(canal, pasta, publicado=False, dry_run=False, rodar=subprocess.run):
    """Devolve (estado, motivo). estado: publicado | entregue | sem_video | sem_espaco | erro | (dry-run) subiria."""
    item = Path(pasta).name
    pdir = REPO / pasta
    if publicado:
        return "publicado", "já publicado (youtube_id no banco): não reenvia"
    try:
        raiz = resolver_raiz(canal, item, rodar)
        dest, flags = destino(canal, item, raiz)
        existe, arqs, conta = listar_drive(dest, rodar, flags, raiz_ausente=raiz is None)
    except Exception as e:  # noqa: BLE001
        return "erro", f"não consegui listar o Drive (nada foi enviado): {e}"
    local = mp4_local(pdir, preparar=False)  # só cria o hardlink em entrega/ se for subir
    tam = local.stat().st_size if local else None
    if "video.mp4" in arqs and (tam is None or arqs["video.mp4"] == tam):
        return "entregue", f"video.mp4 já está no Drive ({arqs['video.mp4']} B)"
    if conta.get("video.mp4", 0) > 1:
        return "erro", f"video.mp4 duplicado no Drive ({conta['video.mp4']}x, nenhum com o tamanho local): não subo outro; resolva à mão"
    if existe and not arqs:
        return "publicado", "pasta do Drive vazia (= já publicado): não reenvia"
    if local is None:
        return "sem_video", f"sem video.mp4 em {pasta}/entrega nem em {pasta}/out: não está pronto"
    if dry_run:
        return "subiria", f"subiria {local.relative_to(REPO)} ({tam} B) → {dest}" + (
            f" (no Drive: {arqs['video.mp4']} B, tamanho diferente)" if "video.mp4" in arqs else "")
    local = mp4_local(pdir, preparar=True)
    r = rodar([str(REPO / "tools/entregar_drive.sh"), canal, item], capture_output=True, text=True, timeout=3600, env=ENV)
    if r.returncode == 3 and "SEM ESPAÇO" in (r.stderr or ""):
        return "sem_espaco", (r.stderr or "").strip()[-200:]
    if r.returncode != 0:
        return "erro", f"entregar_drive.sh rc {r.returncode}: {(r.stderr or '').strip()[-200:]}"
    try:
        raiz = resolver_raiz(canal, item, rodar)
        dest, flags = destino(canal, item, raiz)
        _, arqs, _ = listar_drive(dest, rodar, flags, raiz_ausente=raiz is None)
    except Exception as e:  # noqa: BLE001
        return "erro", f"subiu, mas não consegui conferir: {e}"
    if arqs.get("video.mp4") != tam:
        return "erro", f"conferência falhou: video.mp4 local {tam} B, no Drive {arqs.get('video.mp4')} B"
    return "entregue", f"video.mp4 conferido no Drive ({tam} B)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("canal")
    ap.add_argument("item", nargs="?", help="NNN-slug (pasta em canais/<canal>/videos/)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--publicado", action="store_true", help="trata como já publicado (o vigia lê do banco)")
    ap.add_argument("--raiz-id", action="store_true", help="imprime o ID da pasta do canal no Drive (vazio = não existe); usado pelo entregar_drive.sh")
    a = ap.parse_args()
    if a.raiz_id:
        print(resolver_raiz(a.canal, a.item) or "")
        return
    if not a.item:
        ap.error("item obrigatório")
    st, motivo = entregar(a.canal, f"canais/{a.canal}/videos/{a.item}", publicado=a.publicado, dry_run=a.dry_run)
    print(f"{st}: {motivo}")
    sys.exit(0 if st in ("entregue", "publicado", "subiria") else 1)


if __name__ == "__main__":
    main()
