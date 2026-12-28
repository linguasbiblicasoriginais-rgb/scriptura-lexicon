"""BDB-H/PT e BDB-A/PT: inventário por artigo (CSV) e por módulo (Markdown), lido dos módulos e das fichas.
Uso: python3 -I scripts/bdbh-pt/inventario.py <pasta>          (a pasta com "bdba" no nome trata da seção aramaica)"""
import sys, os, glob, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
D = json.load(open(os.path.join(sys.argv[1], 'dados.json'))); F = D['fonte']; res = {}
for arq in sorted(glob.glob(os.path.join(FICHAS_DIR, '*.json'))):
    d = json.load(open(arq)); nome = os.path.basename(arq)[:-5]
    for f in d.get('fases', []) if isinstance(d, dict) else []:
        for x in f.get('artigos', []): res.setdefault(x['o'], {}).setdefault(f['fase'], []).append(f"{nome}:{x['r']}")
base = os.path.join(RAIZ, 'relatorios', f'BDB-{SIG[-1].upper()}-PT-INVENTARIO'); fases = ['revisao', 'auditoria', 'impresso', 'segunda-leitura', 'remissao']; mod = collections.OrderedDict()
with open(base + '.csv', 'w', newline='', encoding='utf-8') as s:
    w = csv.writer(s, lineterminator='\n'); w.writerow(['ordinal', 'referencia', 'modulo', 'links', *fases, 'estado'])
    for i, f in enumerate(F):
        o = i + 1; r = D['pt'][str(o)]; n = i // 100 + 1; k = len(links(f['html'])); q = res.get(o, {})
        w.writerow([o, f['ref'], f'{n:03d}', k, *(' '.join(q.get(c, [])) for c in fases), r['review_status']])
        m = mod.setdefault(n, collections.Counter()); m['artigos'] += 1; m['links'] += k
        m['corrigidos'] += any(v.endswith(':C') for c in fases for v in q.get(c, [])); m['revistos'] += 'revisao' in q; m['auditados'] += 'auditoria' in q; m['impresso'] += 'impresso' in q; m['pendentes'] += r['review_status'] == 'PENDENCIA_DOCUMENTADA'
c = ['artigos', 'links', 'revistos', 'corrigidos', 'auditados', 'impresso', 'pendentes']; T = collections.Counter()
L = [f'# BDB-{SIG[-1].upper()}/PT: relação de módulos', '', 'Colunas: revistos = passada combinada; corrigidos = artigos com alguma correção em qualquer fase; auditados = auditoria separada; impresso = vistos no livro.', '', '| Módulo | ' + ' | '.join(c) + ' |', '|---' * (len(c) + 1) + '|']
for n, m in mod.items(): T.update(m); L.append(f'| {SIG}-pt-batch-{n:03d} | ' + ' | '.join(str(m[k]) for k in c) + ' |')
L.append('| **Total** | ' + ' | '.join(str(T[k]) for k in c) + ' |')
open(base + '-MODULOS.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print(dict(T))
