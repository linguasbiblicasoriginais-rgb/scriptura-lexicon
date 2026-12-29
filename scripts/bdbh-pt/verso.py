"""Consulta o UXLC. Uso: python3 -I verso.py <pasta> "Genesis 1:1" ["Job 38"] | --lema <consoantes> [livro inglês]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
D = json.load(open(os.path.join(sys.argv[1], 'dados.json'))); U = D['uxlc']; ID = {l[0]: l[1] for l in D['livros']}
cons = lambda s: re.sub('[^\u05d0-\u05ea ]', '', re.sub('[\u05be\u05c0]', ' ', s))
if sys.argv[2] == '--lema':
    q = sys.argv[3]; livro = sys.argv[4] if len(sys.argv) > 4 else None; n = 0
    for nome, i in ID.items():
        if i in U and (not livro or livro == nome):
            for c, vs in U[i].items():
                for v, t in vs.items():
                    if q in cons(t):
                        n += 1
                        if n <= 60: print(f'{nome} {c}:{v}', cons(t)[:160])
    print('total', n)
else:
    for ref in sys.argv[2:]:
        m = re.match(r'^(.+?) (\d+)(?::(\d+))?$', ref); cap = U[ID[m[1]]][m[2]]
        for v in ([m[3]] if m[3] else cap): print(f'{m[1]} {m[2]}:{v}', cap.get(v, 'INEXISTENTE'))
