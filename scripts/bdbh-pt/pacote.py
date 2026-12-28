"""BDB-H/PT: gera pacotes de revisão compactos.
Uso: python3 -I scripts/bdbh-pt/pacote.py <pasta> <primeiro ordinal> <último> <arquivo>
     (no lugar do primeiro ordinal, uma lista "8,15,18" e "-" no lugar do último, para auditoria)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
pasta, ini, fim, saida = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
ORD = [int(x) for x in ini.split(',')] if fim == '-' else range(int(ini), int(fim) + 1)
D = json.load(open(os.path.join(pasta, 'dados.json'))); F = D['fonte']; PT = D['pt']; U = D['uxlc']; DS = D['destinos']
ID = {l[0]: l[1] for l in D['livros']}
FIN = str.maketrans('ךםןףץ', 'כמנפצ')
cons = lambda s: re.sub('[^\u05d0-\u05ea ]', '', re.sub('[\u05be\u05c0]', ' ', s))
def raiz(h):
    p = cons(h).translate(FIN).split(); r = p[0] if p else ''
    if len(r) > 3 and r[-1] == 'ה': r = r[:-1]
    if len(r) == 3 and r[-1] == 'ה': r = r[:-1]
    if len(r) == 3 and r[1] in 'וי': r = r[0] + r[2]
    if len(r) == 3 and r[0] in 'ני': r = r[1:]
    return re.sub('[וי]', '', r) if len(r) > 3 else r
def verso(ref):
    m = re.match(r'^(.+?) (\d+):(\d+)', ref)
    if not m or m[1] not in ID: return None
    return U.get(ID[m[1]], {}).get(m[2], {}).get(m[3])
def tem(k, t):
    ps = cons(t).translate(FIN).split()
    if len(k) > 2: return any(k in w or k in re.sub('[וי]', '', w) for w in ps)
    # raiz curta: só vale a palavra inteira, com prefixos e sufixos, para não casar pedaço de outra
    molde = re.compile('[ובכלמשהיתאנ]{0,3}' + '[וי]?'.join(k) + '[הויכנמת]{0,4}$')
    return any(molde.match(w) for w in ps)
def formas(h):
    t = re.sub('<[^>]*>', '', re.sub(r'<a\b.*?</a>', ' ', h, flags=re.S))
    return collections.Counter(re.findall(f'[{RTL}\u1200-\u139f]+|[\u0370-\u03ff\u1f00-\u1fff]{{2,}}', t))
out = []
for o in ORD:
    r = PT.get(str(o))
    if not r: continue
    s = F[o - 1]; ls = links(s['html']); comp = compacto(s['html'])
    rot = lambda m: f'‹{m[1]} {ls[int(m[1])-1][1]}›'
    L = [f'### {o} {s["headword"]}', 'EN ' + re.sub(r'‹(\d+)›', rot, comp).strip(), 'PT ' + compacto(r['html']).strip()]
    if s['headword'] not in r['preview'] or len(r['preview']) < 200: L.append('RESUMO ' + r['preview'])
    if r['translation_status'] == 'RASCUNHO' and r.get('translation_note'): L.append('NOTA DO TRADUTOR ' + r['translation_note'])
    a, b = formas(s['html']), formas(r['html'])
    if a != b: L.append(f'FORMAS faltam {dict(a - b)} sobram {dict(b - a)}')
    k = raiz(s['headword']); vis = collections.Counter(); tab = {(x[0], x[1]): x for x in DS.get(str(o), [])}
    for n, (ref, lab) in enumerate(ls, 1):
        vis[ref] += 1; d = tab.get((ref, vis[ref])); alvo = d[3] if d else ref
        if ref.startswith('BDB'): 
            if d or ARAM: L.append(f'LINK {n} {lab} → {alvo}')
            continue
        if d and alvo is None: L.append(f'LINK {n} «{lab}» sem destino ({d[4]})'); continue
        t = verso(alvo)
        if d or (t and k and not tem(k, t)):
            L.append(f'REF {n} «{lab}» {alvo}{" [tabela]" if d else ""}: {re.sub(" +"," ",cons(t or "")).strip()[:230]}')
    pt = re.sub('<[^>]*>', '', r['html'] + ' ' + r['preview'])
    sinais = set(re.findall(r'fonte digital|remissão suspensa|destino (?:digital|não)[^.;)]*|[àa] época d\w+ \w+|acadian\w+|ocorrências? textuais?|suprim(?:a|am)-se|nos demais lugares de|\[sic[^\]]*\]|\b(?:the|and|with|times|knot|but)\b', pt))
    if 'proposes' in s['html'] and 'propõe' in pt: sinais.add('propõe (EN proposes)')
    if sinais: L.append('SINAL no PT: ' + ' | '.join(sorted(sinais)))
    out.append('\n'.join(L))
open(saida, 'w', encoding='utf-8').write('\n\n'.join(out) + '\n')
print(saida, len(out), 'artigos', sum(map(len, out)), 'caracteres')
