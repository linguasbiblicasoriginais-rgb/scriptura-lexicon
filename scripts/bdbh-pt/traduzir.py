"""BDB-H/PT: tradução dos artigos ainda sem texto português.
Uso: python3 -I scripts/bdbh-pt/traduzir.py preparar <pasta> <n> [tamanho]   gera n pacotes <pasta>/r/T*.txt com a fonte
     python3 -I scripts/bdbh-pt/traduzir.py validar  <pasta> <T.json> [--lista a,b,c]
     python3 -I scripts/bdbh-pt/traduzir.py admitir  <pasta> <T.json> [...]   guarda como RASCUNHO (fora do site, à espera da revisão)
O texto usa a forma compacta de comum.py: ‹n› = link, <b>, <i>, ^{}, _{}, ¶ = quebra."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
cmd, pasta, resto = sys.argv[1], sys.argv[2], sys.argv[3:]
D = json.load(open(os.path.join(pasta, 'dados.json'))); F, PT = D['fonte'], D['pt']
ORIG = re.compile(f'[{RTL}\u1200-\u139f]+|[\u0370-\u03ff\u1f00-\u1fff]{{2,}}')
def ancoras(h): return [m[0] for m in re.finditer(r'<a\b[^>]*data-ref="[^"]*"[^>]*>.*?</a>', h, re.S)]
def prefixo(h):
    """Cabeçalho da fonte (lema em destaque), reproduzido sem mudança."""
    m = re.match(r'(?:(?!<a\b|<strong|<em).){0,80}?(?:<big>)+.*?(?:</big>)+(?:<su[bp]>.*?</su[bp]>)?(?:<big></big>)?', h, re.S)
    return m[0] if m and '<a ' not in m[0] else ''
def montar(o, pt):
    h = F[o - 1]['html']; pre = prefixo(h); c = compacto(pre); pt = pt.strip()
    if pre and pt.startswith(c): return pre + expandir(pt[len(c):], ancoras(h))
    s = expandir(pt, ancoras(h))
    return re.sub(r'<span dir="rtl">.*?</span>', lambda m: '<big>' + m[0] + '</big>', s, count=1) if pre else s
def erros_de(o, x):
    h = F[o - 1]['html']; s = compacto(h); t = x.get('pt') or ''; e = []
    a, b = re.findall(r'‹(\d+)›', s), re.findall(r'‹(\d+)›', t)
    if a != b: e.append(f'links fora de ordem, perdidos ou repetidos: esperados {len(a)}, vieram {len(b)}' + next((f'; primeiro desvio em ‹{p}›/‹{q}›' for p, q in zip(a, b) if p != q), ''))
    sem = lambda v: re.sub(r'‹\d+›|ψψ', ' ', v)  # ψψ = "Salmos", traduzível
    p, q = collections.Counter(ORIG.findall(sem(s))), collections.Counter(ORIG.findall(sem(t)))
    if p != q: e.append(f'escrita original: faltam {dict(p - q)} sobram {dict(q - p)}')
    for m in ('b', 'i'):
        if t.count(f'<{m}>') != t.count(f'</{m}>'): e.append(f'marca <{m}> desequilibrada')
    if s.count('¶') != t.count('¶'): e.append(f'quebras ¶: {s.count("¶")} na fonte, {t.count("¶")} na tradução')
    if (s.count('^{') + s.count('_{')) != (t.count('^{') + t.count('_{')): e.append('sobrescritos/subscritos diferentes')
    if re.search(r'</?(?!b>|i>)[a-z]+[^>]*>', t): e.append('marca HTML não permitida')
    limpo = lambda v: re.sub(r'\^\{[^}]*\}|<[^>]*>', ' ', v)
    ing = re.findall(r'\b(?:the|and|with|which|times|only|also|from|upon|usually|always|perhaps|probably|elsewhere|against)\b', limpo(t))
    if len(ing) > 0 and not x.get('ingles_ok'): e.append(f'inglês residual: {ing[:6]} (se for citação de título, acrescente "ingles_ok":"motivo")')
    if len(limpo(t)) < .85 * len(limpo(s)) and len(s) > 200: e.append('tradução curta demais: há omissão?')
    if not x.get('resumo') or len(x['resumo']) > 220: e.append('resumo ausente ou com mais de 220 caracteres')
    if not e:
        try:
            m = montar(o, t)
            if [l[0] for l in links(m)] != [l[0] for l in links(h)]: e.append('sequência de links alterada')
            if m.count('<span') != m.count('</span>'): e.append('spans desequilibrados')
        except Exception as z: e.append(f'montagem: {z}')
    return e
def validar(arq, lista=None):
    er, vistos = [], {}
    for x in json.load(open(arq, encoding='utf-8'))['artigos']:
        o = x.get('o')
        if o in vistos: er.append(f'{o}: repetido')
        vistos[o] = x; er += [f'{o}: {z}' for z in erros_de(o, x)]
    falta = [o for o in lista or [] if o not in vistos]
    if falta: er.append(f'faltam artigos: {falta}')
    return er, vistos
if cmd == 'preparar':
    R = os.path.join(pasta, 'r'); os.makedirs(R, exist_ok=True); alvo = int(resto[1]) if len(resto) > 1 else 36000
    fila = [o for o in range(1, len(F) + 1) if str(o) not in PT]; k = max([int(os.path.basename(a)[1:-4]) for a in glob.glob(R + '/T*.txt')
        if os.path.exists(a[:-4] + '.json')] + [int(m) for r in PT.values() for m in re.findall(r'^T(\d+)$', r.get('translator', ''))] + [0])
    for a in glob.glob(R + '/T*.txt'):
        if not os.path.exists(a[:-4] + '.json'): os.remove(a)
    lotes, soma = [[]], 0
    for o in fila:
        c = len(compacto(F[o - 1]['html']))
        if lotes[-1] and soma + c > alvo: lotes.append([]); soma = 0
        lotes[-1].append(o); soma += c
    for l in lotes[:int(resto[0])] if fila else []:
        k += 1; nome = f'T{k:03d}'; t = ','.join(map(str, l)); corpo = []
        for o in l:
            h = F[o - 1]['html']; ls = links(h)
            corpo.append(f'### {o} {F[o-1]["headword"]}\n' + compacto(h).strip() + ('\nROTULOS ' + ' '.join(f'‹{n} {r}›' for n, (_, r) in enumerate(ls, 1)) if ls else ''))
        s = (f'PEDIDO: tradução {nome}, {len(l)} artigos\nSaída: {R}/{nome}.json\n'
             f'Validar (na raiz do repositório): python3 -I scripts/bdbh-pt/traduzir.py validar {pasta} {R}/{nome}.json --lista {t}\n\n' + '\n\n'.join(corpo) + '\n')
        open(f'{R}/{nome}.txt', 'w', encoding='utf-8').write(s); print(nome, len(l), len(s), l[0], l[-1])
elif cmd == 'validar':
    er, v = validar(resto[0], [int(x) for x in resto[2].split(',')] if len(resto) > 2 else None)
    print('INVALIDO\n' + '\n'.join(er) if er else f'VALIDO {len(v)}'); sys.exit(bool(er))
elif cmd == 'admitir':
    for arq in resto:
        er, v = validar(arq); nome = os.path.basename(arq)[:-5]; por = collections.defaultdict(list)
        if er: print(nome, 'INVALIDO', er[:3]); continue
        for o, x in v.items(): por[(o - 1) // 100 + 1].append((o, x))
        for n, l in por.items():
            ob = carregar(n)[3]; tem = {r['ordinal'] for r in ob['records']}
            for o, x in l:
                if o in tem: print(nome, o, 'já existe'); continue
                ob['records'].append({'ordinal': o, 'headword': F[o - 1]['headword'], 'ref': F[o - 1]['ref'], 'html': montar(o, x['pt']),
                    'source_blob_sha': ob['sourceBlobSha'], 'translation_status': 'RASCUNHO', 'collation_status': 'COLACIONADO', 'preview': x['resumo'],
                    'validation_status': 'VALIDADO_ESTATICAMENTE', 'audit_status': 'BLOQUEADA', 'publication_status': 'PREPARADO', 'integration_status': 'NAO_INTEGRADO',
                    'editorial_evidence': f'auditoria/{SIG}-pt/', 'translator': nome, **({'translation_note': x['nota']} if x.get('nota') else {})})
            ob['records'].sort(key=lambda r: r['ordinal']); salvar(n, ob)
        print(nome, 'ADMITIDO', len(v))
