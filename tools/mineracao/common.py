"""Config e utilidades comuns da mineração navegada. Config = <saida>/config.json (criada por `minerar.py init`)."""
import json, os, re, sys, time, urllib.parse, subprocess, datetime as dt
NAV = "/home/hermes/workspace/_infra/navegador"
TOOLS = "/home/hermes/workspace/fabrica-youtube/tools"
PROXY_SOCKS = "127.0.0.1:40000"
STOP = set("the a an of to in and is for on you with that this it are was be as at by from or your we i my how what why who not they their its have has but all can will do does did into than then so if just out up one more most about there when which were been had".split())
GL = {"en": "US", "es": "US", "pt": "BR", "fr": "FR", "de": "DE"}

def cfg(P):
    return json.load(open(os.path.join(P, "config.json")))

def nicho_re(c):
    return re.compile(c["nicho_regex"], re.I)

def load(path, default=None):
    return json.load(open(path)) if os.path.exists(path) else ({} if default is None else default)

def save(path, d):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)

def autocomplete_um(q, hl, gl):
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode({"client": "youtube", "ds": "yt", "hl": hl, "gl": gl, "oe": "utf-8", "q": q})
    for t in range(2):
        r = subprocess.run(["curl", "-s", "-m", "20", "--socks5-hostname", PROXY_SOCKS, url], capture_output=True)
        m = re.search(r"\((\[.*\])\)\s*$", r.stdout.decode("utf-8", "replace"), re.S)
        if r.returncode == 0 and m:
            try: return [s[0] for s in json.loads(m.group(1))[1]]
            except Exception: pass
        time.sleep(2 + t * 3)
    return None
