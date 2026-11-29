"""Mix da B2 sem tocar no tools/mix.py (outro job mexe nele): executa o mix.py com var=B2, usando a duração da B no storyboard.json
(mesma voz e mesmos blocos) e os ganchos de remotion/sfx-B2.json. Herda o GAIN atual do mix.py (stamp 0.45). Saída: audio-mix/mix-B2.wav"""
import os, sys
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(f"{AQ}/tools/mix.py").read().replace("sb[var]", 'sb["B"]')
assert 'sb["B"]' in src
sys.argv = [f"{AQ}/tools/mix.py", "B2"]
exec(compile(src, f"{AQ}/tools/mix.py", "exec"), {"__file__": f"{AQ}/tools/mix.py", "__name__": "__main__"})
