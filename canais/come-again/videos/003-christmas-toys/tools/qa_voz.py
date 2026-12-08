import json, subprocess, re, sys, difflib
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
num = {"1970":"nineteen seventy","1987":"nineteen eighty seven","1988":"nineteen eighty eight","1978":"nineteen seventy eight","1986":"nineteen eighty six","1985":"nineteen eighty five"}
def norm(t):
    t = t.lower().replace("…"," ").replace("-"," ")
    t = re.sub(r"[^a-z0-9 ]"," ",t); return t.split()
import os, time
T0=time.time()
res = json.load(open("audio/qa_whisper.json")) if os.path.exists("audio/qa_whisper.json") else {}; dur = {}
for b in json.load(open("blocos.json")):
    if b["id"] in res: dur[b["id"]]=res[b["id"]]["dur"]; continue
    if time.time()-T0>480: print("TEMPO: rode de novo"); break
    p = f"audio/{b['id']}.mp3"
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32); dur[b["id"]] = len(x)/16000
    segs,_ = m.transcribe(x, language="en", beam_size=1)
    ref = norm(b["texto"]); hyp = norm(" ".join(s.text for s in segs))
    r = difflib.SequenceMatcher(None, ref, hyp).ratio()
    res[b["id"]] = {"dur": round(dur[b["id"]],2), "sim": round(r,3), "hyp": " ".join(hyp)}
    json.dump(res, open("audio/qa_whisper.json","w"), indent=1)
    print(b["id"], res[b["id"]]["dur"], res[b["id"]]["sim"], "" if r>.93 else " ".join(hyp))
json.dump(res, open("audio/qa_whisper.json","w"), indent=1)
print("total", round(sum(dur.values()),1))
