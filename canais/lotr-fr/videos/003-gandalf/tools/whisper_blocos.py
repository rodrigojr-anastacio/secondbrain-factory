"""QA da voz: Whisper (small, fr) em cada audio/<id>.mp3 e comparação com o texto do bloco sem tags. Retomável (qa/whisper_blocos.json)."""
import difflib, json, os, re, subprocess, sys, time, unicodedata
import numpy as np
from faster_whisper import WhisperModel
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(V)
TAG = re.compile(r"\[[^]]*\]")
def norm(t):
    t = unicodedata.normalize("NFKD", t.lower()); t = "".join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)
blocos = json.load(open("blocos.json", encoding="utf-8"))
arq = "qa/whisper_blocos.json"
res = json.load(open(arq)) if os.path.exists(arq) else {}
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
t0 = time.time(); limite = float(sys.argv[1]) if len(sys.argv) > 1 else 500
for b in blocos:
    if b["id"] in res: continue
    if time.time() - t0 > limite: break
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"audio/{b['id']}.mp3", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(raw, dtype=np.float32), language="fr", beam_size=1, vad_filter=False)
    hyp = " ".join(s.text.strip() for s in segs)
    ref = TAG.sub("", b["texto"])
    r = difflib.SequenceMatcher(None, norm(ref), norm(hyp), autojunk=False).ratio()
    res[b["id"]] = {"pct": round(100 * r, 1), "hyp": hyp, "tags": [w for w in norm(hyp) if w in {"break", "emphasis", "pause"}]}
    json.dump(res, open(arq, "w"), ensure_ascii=False, indent=0)
print(len(res), "/", len(blocos), "blocos")
