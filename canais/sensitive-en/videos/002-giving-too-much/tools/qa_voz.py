#!/usr/bin/env python3
"""QA voz × roteiro bloco a bloco (Whisper small, ffmpeg->numpy). Saída: qa/voz_blocos.json"""
import json, re, subprocess, difflib, unicodedata, numpy as np
from faster_whisper import WhisperModel
TAG = re.compile(r"\[[a-z][a-z -]*\]\s*")
def norm(t):
    t = unicodedata.normalize("NFKD", t.lower()); t = "".join(c for c in t if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+", t)
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
out = {}
for b in json.load(open("blocos.json")):
    raw = subprocess.run(["ffmpeg","-v","error","-i",f"audio/{b['id']}.mp3","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout
    segs,_ = m.transcribe(np.frombuffer(raw,dtype=np.float32), language="en", beam_size=1)
    hyp = norm(" ".join(s.text for s in segs)); ref = norm(TAG.sub("", b["texto"]))
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    out[b["id"]] = dict(pct=round(100*sm.ratio(),1), ref=len(ref), hyp=len(hyp))
    print(b["id"], out[b["id"]], flush=True)
json.dump(out, open("qa/voz_blocos.json","w"), indent=0)
p=[v["pct"] for v in out.values()]; print("media", round(sum(p)/len(p),1), "min", min(p), [k for k,v in out.items() if v["pct"]<93])
