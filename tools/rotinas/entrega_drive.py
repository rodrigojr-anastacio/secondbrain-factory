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


def destino(canal, item):
    return f"gdrive:Youtube/{nome_canal(canal)}/{item}"


def listar_drive(dest, rodar=subprocess.run):
    """Devolve (existe, {nome: tamanho}) ou levanta RuntimeError se o rclone falhar por outro motivo."""
    r = rodar(["rclone", "lsjson", dest, "--max-depth", "1", "--files-only"], capture_output=True, text=True,
              timeout=RCLONE_TIMEOUT, env=ENV)
    if r.returncode == 3 or "directory not found" in (r.stderr or ""):
        return False, {}
    if r.returncode != 0:
        raise RuntimeError(f"rclone lsjson rc {r.returncode}: {(r.stderr or '').strip()[-200:]}")
    return True, {f["Name"]: int(f["Size"]) for f in json.loads(r.stdout or "[]")}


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
    dest = destino(canal, item)
    try:
        existe, arqs = listar_drive(dest, rodar)
    except Exception as e:  # noqa: BLE001
        return "erro", f"não consegui listar o Drive: {e}"
    local = mp4_local(pdir, preparar=False)  # só cria o hardlink em entrega/ se for subir
    tam = local.stat().st_size if local else None
    if "video.mp4" in arqs and (tam is None or arqs["video.mp4"] == tam):
        return "entregue", f"video.mp4 já está no Drive ({arqs['video.mp4']} B)"
    if existe and not arqs:
        return "publicado", "pasta do Drive vazia (= já publicado): não reenvia"
    if local is None:
        return "sem_video", f"sem video.mp4 em {pasta}/entrega nem em {pasta}/out: não está pronto"
    if dry_run:
        return "subiria", f"subiria {local.relative_to(REPO)} ({tam} B) → {dest}" + (
            f" (no Drive: {arqs['video.mp4']} B, tamanho diferente)" if "video.mp4" in arqs else "")
    local = mp4_local(pdir, preparar=True)
    r = rodar([str(REPO / "tools/entregar_drive.sh"), canal, item], capture_output=True, text=True, timeout=3600, env=ENV)
    if r.returncode == 3:
        return "sem_espaco", (r.stderr or "").strip()[-200:]
    if r.returncode != 0:
        return "erro", f"entregar_drive.sh rc {r.returncode}: {(r.stderr or '').strip()[-200:]}"
    try:
        _, arqs = listar_drive(dest, rodar)
    except Exception as e:  # noqa: BLE001
        return "erro", f"subiu, mas não consegui conferir: {e}"
    if arqs.get("video.mp4") != tam:
        return "erro", f"conferência falhou: video.mp4 local {tam} B, no Drive {arqs.get('video.mp4')} B"
    return "entregue", f"video.mp4 conferido no Drive ({tam} B)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("canal")
    ap.add_argument("item", help="NNN-slug (pasta em canais/<canal>/videos/)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--publicado", action="store_true", help="trata como já publicado (o vigia lê do banco)")
    a = ap.parse_args()
    st, motivo = entregar(a.canal, f"canais/{a.canal}/videos/{a.item}", publicado=a.publicado, dry_run=a.dry_run)
    print(f"{st}: {motivo}")
    sys.exit(0 if st in ("entregue", "publicado", "subiria") else 1)


if __name__ == "__main__":
    main()
