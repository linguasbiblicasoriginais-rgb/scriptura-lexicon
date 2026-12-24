"""BDB-H/PT: lista os artigos de uma ficha que exigem auditoria separada (corrigidos, pendentes e complexos).
Uso: python3 -I scripts/bdbh-pt/fila-auditoria.py <pasta> <ficha.json> [<ficha.json> ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
F = json.load(open(os.path.join(sys.argv[1], 'dados.json')))['fonte']
for arq in sys.argv[2:]:
    fases = json.load(open(arq))['fases']
    if any(f['fase'] == 'auditoria' for f in fases): continue
    fila, tam = [], 0
    for x in fases[0]['artigos']:
        h = F[x['o'] - 1]['html']; n = len(re.sub('<[^>]*>', '', h))
        if x['r'] != 'A' or n >= 1500 or len(links(h)) >= 40: fila.append(x['o']); tam += n
    print(os.path.basename(arq), len(fila), 'artigos', tam, 'caracteres', ','.join(map(str, fila)))
    for x in fases[0]['artigos']:
        if x['r'] == 'P': print('  pendência', x['o'], x['nota'])
