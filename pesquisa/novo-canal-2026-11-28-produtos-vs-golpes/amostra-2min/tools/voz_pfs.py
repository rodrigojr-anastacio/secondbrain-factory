"""Voz da amostra PFS (sem canal): reaproveita funções de tools/tts_fish.py, modo por frase, custo em financas.consumo (projeto pfs-amostra)."""
import sys, os, json, hashlib
sys.path.insert(0, os.path.expanduser("~/workspace/fabrica-youtube/tools"))
import tts_fish as T
voz, modelo = sys.argv[1], "s2.1-pro"
entrada, saida = sys.argv[2], sys.argv[3]
key = T.chave(); os.makedirs(saida + "/frases", exist_ok=True)
tot = 0
for bid, texto in T.blocos(entrada):
    partes = []
    for f in T.frases(texto):
        h = hashlib.sha1((voz + modelo + f).encode()).hexdigest()[:12]
        p = f"{saida}/frases/{h}.mp3"
        if not os.path.exists(p):
            T.gerar(key, voz, modelo, None, f, p); tot += len(f.encode())
        partes.append(T.ler(p))
    T.juntar(partes, 0.32, f"{saida}/{bid}.mp3"); print(bid, "ok")
custo = tot * T.preco(modelo) / 1e6
print("bytes", tot, "US$", round(custo, 4))
def reg(con):
    con.execute("INSERT INTO financas.consumo (dominio, projeto, fornecedor, servico, quantidade, unidade, custo, moeda, notas) VALUES ('youtube','pfs-amostra','Fish Audio',%s,%s,'bytes',%s,'USD','amostra PFS voz '||%s)", (f"tts {modelo}", tot, custo, voz[:8]))
T.tentar(reg)
