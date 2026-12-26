"""BDB-H/PT: utilidades comuns da revisão (forma compacta reversível dos artigos)."""
import json, os, re, sys, collections, hashlib
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
# As mesmas ferramentas servem à seção aramaica (BDB-A, 863 artigos): basta que o nome da pasta de trabalho contenha "bdba".
ARAM = any('bdba' in a for a in sys.argv[1:])
SIG = 'bdba' if ARAM else 'bdbh'
TOTAL = 863 if ARAM else 11015
FICHAS_DIR = os.path.join(RAIZ, 'auditoria', SIG + '-pt')
RTL = '\u0590-\u05ff\u0600-\u06ff\u0700-\u074f\u0750-\u077f\u0800-\u083f\ufb1d-\ufdff\ufe70-\ufeff'
ABRE = {'strong': '<b>', 'em': '<i>', 'sup': '^{', 'sub': '_{'}
FECHA = {'strong': '</b>', 'em': '</i>', 'sup': '}', 'sub': '}'}

def pecas(html):
    """Lista de (texto compacto, html). Links viram ‹n›; marcas sem valor editorial ficam ocultas."""
    r, n = [], 0
    for m in re.finditer(r'<a\b[^>]*data-ref="[^"]*"[^>]*>.*?</a>|</?[a-zA-Z!][^>]*>|[^<]+|<', html, re.S):
        t = m[0]
        if t.startswith('<a data-bdbh-impresso'):
            g = re.search(r'data-ref="([^"]*)"[^>]*>(.*?)</a>', t, re.S); r.append((f'‹+{g[1]}|{g[2]}›', t)); continue
        if t.startswith('<a ') and t.endswith('</a>'):
            n += 1; r.append((f'‹{n}›', t)); continue
        if t[0] != '<' or t == '<':
            r += [(c, c) for c in t]; continue
        g = re.match(r'<(/?)(\w+)', t)
        if not g: r.append((t, t)); continue
        nome = g[2].lower()
        if nome == 'br': r.append(('¶', t))
        elif nome in ABRE: r.append((FECHA[nome] if g[1] else ABRE[nome], t))
        elif nome in ('span', 'big', 'bdi'): r.append(('', t))
        else: r.append((t, t))
    return r

def compacto(html):
    return ''.join(p[0] for p in pecas(html))

# Citações que a fonte digital perdeu e o livro impresso traz: ‹+Job 22:26|Jb 22:26› ou ‹+BDB, אָב|אב›.
# Ficam fora da sequência de links da fonte e da tabela de destinos.
def ancora_impressa(ref, rotulo):
    return f'<a data-bdbh-impresso="1" data-ref="{ref}" href="/{ref.replace(" ", "_") if ref.startswith("BDB") else ref.replace(" ", ".").replace(":", ".")}">{rotulo}</a>'

def links(html):
    html = re.sub(r'<a data-bdbh-impresso\b.*?</a>', '', html, flags=re.S)
    return [(m[1], re.sub('<[^>]*>', '', m[2]).strip()) for m in
            re.finditer(r'<a\b[^>]*data-ref="([^"]*)"[^>]*>(.*?)</a>', html, re.S)]

def expandir(novo, ancoras, envolver=True):
    extra = []
    def guarda(m): extra.append(ancora_impressa(m[1], m[2])); return f'‹+{len(extra)}›'
    novo = re.sub(r'‹\+([^|›]+)\|([^›]+)›', guarda, novo)
    s = re.sub('|'.join(re.escape(x) for x in ('<b>', '</b>', '<i>', '</i>')),
               lambda m: {'<b>': '<strong>', '</b>': '</strong>', '<i>': '<em>', '</i>': '</em>'}[m[0]], novo)
    s = re.sub(r'\^\{([^{}]*)\}', r'<sup>\1</sup>', s)
    s = re.sub(r'_\{([^{}]*)\}', r'<sub>\1</sub>', s).replace('¶', '<br>')
    if envolver:
        s = re.sub(f'[{RTL}][{RTL}\u200c-\u200f]*(?:[ ־][{RTL}][{RTL}\u200c-\u200f]*)*',
                   lambda m: '<span dir="rtl">' + m[0] + '</span>', s)
    s = re.sub(r'‹(\d+)›', lambda m: ancoras[int(m[1]) - 1], s)
    return re.sub(r'‹\+(\d+)›', lambda m: extra[int(m[1]) - 1], s)

def editar(html, velho, novo):
    """Troca um trecho único da forma compacta, conservando links e marcas; erro se ambíguo."""
    ps = pecas(html); comp = ''.join(p[0] for p in ps)
    if velho == novo: raise ValueError('edição vazia')
    if comp.count(velho) != 1: raise ValueError(f'trecho ocorre {comp.count(velho)}x: {velho[:60]}')
    i = comp.index(velho); f = i + len(velho); pos = 0; a = b = None
    for k, p in enumerate(ps):
        if p[0] and pos == i and a is None: a = k
        pos += len(p[0])
        if p[0] and pos == f: b = k; break
        if a is None and p[0] and pos > i: raise ValueError('início no meio de uma marca')
    if a is None or b is None: raise ValueError('limite no meio de uma marca')
    def saldo():
        pil = []; fecha = 0
        for c, h in ps[a:b + 1]:
            g = re.match(r'<(/?)(\w+)', h) if h[0] == '<' and not h.startswith('<a ') else None
            if not g or g[2].lower() in ('br', 'hr', 'img'): continue
            if not g[1]: pil.append(g[2])
            elif pil: pil.pop()
            else: fecha += 1
        return len(pil), fecha
    for _ in range(12):
        ab, fe = saldo()
        if fe and a > 0 and ps[a - 1][0] == '' : a -= 1
        elif ab and b + 1 < len(ps) and ps[b + 1][0] == '': b += 1
        else: break
    if saldo() != (0, 0): raise ValueError('trecho parte uma marca; inclua o trecho formatado inteiro: ' + velho[:60])
    prof = 0
    for c, h in ps[:a]:
        if h.startswith('<span'): prof += 1
        elif h.startswith('</span'): prof -= 1
    anc = [h for c, h in ps if h.startswith('<a ') and h.endswith('</a>') and not h.startswith('<a data-bdbh-impresso')]
    antes = sorted(re.findall(r'‹\d+›', velho)); depois = sorted(re.findall(r'‹\d+›', novo))
    if antes != depois: raise ValueError('links perdidos ou repetidos: ' + velho[:60])
    return ''.join(h for c, h in ps[:a]) + expandir(novo, anc, prof == 0) + ''.join(h for c, h in ps[b + 1:])

def modulo(n): return os.path.join(RAIZ, 'lexicons', f'{SIG}-pt-batch-{n:03d}.js')

# Traduções ainda não revistas ficam fora do site, em auditoria/bdbh-pt/rascunhos/NNN.json, com translation_status RASCUNHO.
# carregar() junta os dois conjuntos; salvar() devolve cada registro ao seu lugar e publica o que deixou de ser rascunho.
def rascunhos(n): return os.path.join(FICHAS_DIR, 'rascunhos', f'{n:03d}.json')

def carregar(n):
    if os.path.exists(modulo(n)):
        t = open(modulo(n), encoding='utf-8').read()
    else:  # módulo novo: mesmo rodapé dos anteriores
        t = open(os.path.join(RAIZ, 'lexicons', 'bdbh-pt-batch-090.js'), encoding='utf-8').read(); k = 'window.ScripturaBDBHpt.batch090='; i = t.index(k) + len(k)
        o, e = json.JSONDecoder().raw_decode(t, i); fonte = open(os.path.join(RAIZ, 'lexicons', f'{SIG}-batch-{n:03d}.js'), 'rb').read()
        blob = hashlib.sha1(b'blob %d\0' % len(fonte) + fonte).hexdigest()
        novo = {'sourceModule': f'{SIG}-batch-{n:03d}', 'sourceBlobSha': blob, 'records': []}
        t = t[:i].replace('batch090', f'batch{n:03d}') + json.dumps(novo) + re.sub(r'(batch-?|Pt)090', lambda m: f'{m[1]}{n:03d}', t[e:])
        if ARAM:
            for a, b in (('ScripturaBDBHpt.', 'ScripturaBDBApt.'), ('ScripturaBDBHpt=window.ScripturaBDBHpt|', 'ScripturaBDBApt=window.ScripturaBDBApt|'), ('data-bdbh-ordinal', 'data-bdba-ordinal'),
                         ('bdbh-batch-', 'bdba-batch-'), ('overlayBdbhPt', 'overlayBdbaPt'), ('BDB-H/PT', 'BDB-A/PT')): t = t.replace(a, b)
    k = f'window.ScripturaBDB{"A" if ARAM else "H"}pt.batch{n:03d}='
    i = t.index(k) + len(k); o, e = json.JSONDecoder().raw_decode(t, i)
    if os.path.exists(rascunhos(n)): o['records'] = sorted(o['records'] + json.load(open(rascunhos(n), encoding='utf-8')), key=lambda r: r['ordinal'])
    return t, i, e, o

def salvar(n, o):
    t, i, e, _ = carregar(n); ras = [r for r in o['records'] if r['translation_status'] == 'RASCUNHO']
    pub = dict(o, records=[r for r in o['records'] if r['translation_status'] != 'RASCUNHO'])
    novo = (t[:i] + json.dumps(pub, ensure_ascii=False, indent=2) + t[e:]).encode('utf-8')  # falha antes de abrir o arquivo
    if pub['records']: open(modulo(n), 'wb').write(novo); listar(n)
    p = rascunhos(n); os.makedirs(os.path.dirname(p), exist_ok=True)
    if ras: open(p, 'wb').write(json.dumps(ras, ensure_ascii=False, indent=1).encode('utf-8'))
    elif os.path.exists(p): os.remove(p)

def listar(n):
    """Garante o módulo no manifesto, logo depois da fonte correspondente."""
    p = os.path.join(RAIZ, 'lexicon-modules.json'); s = open(p, encoding='utf-8').read(); nome = f'lexicons/{SIG}-pt-batch-{n:03d}.js'
    if nome in s: return
    m = json.loads(s); m.insert(m.index(nome.replace('-pt-', '-')) + 1, nome); open(p, 'w', encoding='utf-8').write(json.dumps(m, ensure_ascii=False, indent=2) + '\n')
