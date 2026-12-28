"""BDB-H/PT: pacotes K, segunda leitura (por outro agente) do que a conferência no livro impresso corrigiu ou deixou pendente.
Uso: python3 -I scripts/bdbh-pt/segunda-leitura.py <pasta> <artigos por pacote>"""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
P, N = sys.argv[1], int(sys.argv[2]); R = os.path.join(P, 'r'); D = json.load(open(os.path.join(P, 'dados.json'))); PT = D['pt']
itens, lidos = {}, set()
for arq in sorted(glob.glob(os.path.join(FICHAS_DIR, '*.json'))):
    d = json.load(open(arq)); nome = os.path.basename(arq)[:-5]
    for f in d.get('fases', []) if isinstance(d, dict) else []:
        for x in f['artigos']:
            if f['fase'] == 'segunda-leitura': lidos.add(x['o'])
            if f['fase'] == 'impresso' and x['r'] != 'A': itens.setdefault(x['o'], []).append((nome, x))
fila = sorted((o for o in itens if o not in lidos), key=lambda o: (itens[o][0][1]['escaner']['pagina'], o))
k = max([int(os.path.basename(a)[1:-5]) for a in glob.glob(os.path.join(FICHAS_DIR, 'K*.json'))] or [0])
for i in range(0, len(fila), N):
    g = fila[i:i + N]; k += 1; nome = f'K{k:02d}'; corpo = []
    for o in g:
        c = [f"### {o} {PT[str(o)]['headword']}"]
        for n, x in itens[o]:
            c.append(f"p. {x['escaner']['pagina']} | {x['r']} | {x['nota']}\nLEITURA {x['escaner']['leitura']}")
            for e in x.get('edicoes') or []: c.append(f"DE   {e['de']}\nPARA {e['para']}\nPOR  {e['por']}")
            for q in x.get('refs') or []: c.append(f"DESTINO link {q['n']} → {q['alvo']} ({q['tipo']})")
            if x.get('resumo'): c.append('RESUMO ' + x['resumo'])
        os.makedirs(os.path.join(R, 'k'), exist_ok=True)
        open(os.path.join(R, 'k', f'{o}.txt'), 'w').write(f"EN {compacto(D['fonte'][o - 1]['html'])}\nPT {compacto(PT[str(o)]['html'])}\nRESUMO {PT[str(o)]['preview']}\n")
        corpo.append('\n'.join(c) + '\n')
    l = ','.join(map(str, g)); t = '\n'.join(corpo)
    open(os.path.join(R, nome + '.txt'), 'w').write(f'PEDIDO: segunda leitura {nome}\nTexto integral atual de cada artigo: {R}/k/ORDINAL.txt\nSaída: {R}/{nome}.json\nValidar: python3 -I scripts/bdbh-pt/aplicar.py {P} {R}/{nome}.json --validar --lista {l}\n\n{t}')
    print(nome, len(g), len(t), itens[g[0]][0][1]['escaner']['pagina'], itens[g[-1]][0][1]['escaner']['pagina'])
