"""Clipes image-to-video da variante A (fal Kling 2.5 Turbo Pro, US$ 0,07/s, preço conferido na API em 29/11/2026). Uso: clipes_fal.py V01 [V02...]"""
import sys, os, json, time, base64, urllib.request
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/tools"))
from db import tentar
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = "fal-ai/kling-video/v2.5-turbo/pro/image-to-video"
K = [l.split("=", 1)[1].strip() for l in open(os.path.expanduser("~/.segredos/fal.env")) if l.startswith("FAL_KEY=")][0]
H = {"Authorization": f"Key {K}", "Content-Type": "application/json"}
def req(u, d=None):
    r = urllib.request.Request(u, data=json.dumps(d).encode() if d is not None else None, headers=H, method="POST" if d is not None else "GET")
    return json.load(urllib.request.urlopen(r, timeout=120))
clipes = {c["id"]: c for c in json.load(open(f"{AQ}/clipes-ia.json"))}
for cid in sys.argv[1:]:
    c = clipes[cid]
    img = "data:image/jpeg;base64," + base64.b64encode(open(f"{AQ}/remotion/public/img/foto/{cid}.jpg", "rb").read()).decode()
    s = req(f"https://queue.fal.run/{EP}", dict(image_url=img, prompt=c["prompt"], duration="5", negative_prompt="people's faces, text, logos, watermark, blur, distortion", cfg_scale=0.5))
    print(cid, "enviado", s["request_id"], flush=True)
    t0 = time.time()
    while True:
        st = req(s["status_url"])
        if st["status"] == "COMPLETED": break
        if time.time() - t0 > 540: sys.exit(f"{cid}: timeout")
        time.sleep(8)
    res = req(s["response_url"])
    url = res["video"]["url"]
    urllib.request.urlretrieve(url, f"{AQ}/remotion/public/clips/{cid}.mp4")
    custo = 0.07 * 5
    print(cid, "ok", round(time.time() - t0), "s", flush=True)
    def reg(con):
        con.execute("INSERT INTO financas.consumo (dominio, projeto, fornecedor, servico, quantidade, unidade, custo, moeda, notas) VALUES ('youtube','pfs-amostra','fal.ai',%s,5,'seconds',%s,'USD','amostra PFS clipe '||%s)", (EP, custo, cid))
    tentar(reg)
