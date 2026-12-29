"""BDB-H/PT e BDB-A/PT: por extenso as abreviaturas gramaticais do BDB (Pf., Impf., sf., cstr., n. pr. loc., 3 ms. …), siglas bíblicas e
números dos resumos, e "&" em prosa. Só texto fora de links, sobrescritos e escritas originais; o sentido não muda.
Uso: python3 -I scripts/bdbh-pt/abreviaturas.py [bdba] [--gravar]"""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
import collections
NUM = {'sg': 'singular', 'sing': 'singular', 's': 'singular', 'pl': 'plural', 'du': 'dual'}; GEN = {'m': 'masculina ', 'f': 'feminina ', 'c': 'comum ', '': ''}
def pessoa(m):
    g, n = m[2] or '', m[3] or ''
    return f"{m[1]}.ª pessoa {GEN[g]}{NUM.get(n, '')}".rstrip()
def nsub(m):
    g = {'m': 'masculino', 'f': 'feminino', 'masc': 'masculino', 'fem': 'feminino'}[m[2]]
    return 'substantivo ' + (f'[{g}]' if m[1] else g)
ANT = r'(?<![\w.\u0370-\u03ff\u1f00-\u1fff-])'
NAO = r'(?!\s*(?:[ivxlc]+\b|\d))'  # "pl. xii", "Part. 2": estampa, parte
R = [
 (r'\bn\. ?pr\. ?m\.', 'nome próprio masculino'), (r'\bn\. ?pr\. ?f\.', 'nome próprio feminino'), (r'\bn\. ?pr\. ?loc\.', 'nome próprio de lugar'),
 (r'\bn\. ?pr\. ?gent\.', 'nome próprio gentílico'), (r'\bn\. ?pr\. ?(?:div|dei)\.', 'nome próprio de divindade'), (r'\bn\. ?pr\. ?mont\.', 'nome próprio de monte'),
 (r'\bn\. ?pr\. ?(?:fl|flum)\.', 'nome próprio de rio'), (r'\bn\. ?pr\. ?terr\.', 'nome próprio de território'), (r'\bn\. ?próp\. ?m\.', 'nome próprio masculino'), (r'\bn\. ?próp\. ?f\.', 'nome próprio feminino'), (r'\bn\. ?pr(?:óp)?\.(?=[a-z])', 'nome próprio '), (r'\bn\. ?pr(?:óp)?\.', 'nome próprio'),
 (ANT + r'(?:n|subst|s)\. ?(\[?)(m|f|masc|fem)\.\]?', nsub), (ANT + r'n\. (?=sing|sg\.|pl\.|colet|abstr)', 'substantivo '),
 (ANT + r'adj\. ?m\.', 'adjetivo masculino'), (ANT + r'adj\. ?f\.', 'adjetivo feminino'), (ANT + r'[Aa]dj\.', 'adjetivo'), (ANT + r'[Aa]dv\.', 'advérbio'), (ANT + r'vb\.', 'verbo'), (ANT + r'[Ss]ubst\.', 'substantivo'),
 (r'(?<![\w.:–-])(?<!sob )(?<!ver )(?<!v\. )(?<!acepção )(?<!cf\. )(?<!nº )([123])(?:\.?ª)? ?(m|f|c)?\.? ?(sg|sing|s|pl)\.', pessoa),
 (ANT + r'm\. ?(?:sg|sing)\.', 'masculino singular'), (ANT + r'f\. ?(?:sg|sing)\.', 'feminino singular'), (ANT + r'm\. ?pl\.', 'masculino plural'), (ANT + r'f\. ?pl\.', 'feminino plural'),
 (ANT + r'ms\.', 'masculino singular'), (ANT + r'fs\.', 'feminino singular'), (ANT + r'mpl\.', 'masculino plural'), (ANT + r'fpl\.', 'feminino plural'),
 (r'\b(?:c\. |com )(?:sf|suf)\.', 'com sufixo'), (r'\b([Dd]e|[Dd]o|[Oo]|[Oo]s|[Uu]m|[Cc]f\.|[Nn]o|[Aa]o|[Ss]em|[Pp]elo) (?:sf|suf)\.', r'\1 sufixo'), (ANT + r'(?:sf|[Ss]uf)\.', 'com sufixo'),
 (ANT + r'(?:Pf|[Pp]erf)\.', 'perfeito'), (ANT + r'(?:Impf|[Ii]mperf)\.', 'imperfeito'), (ANT + r'[Ii]nf\.', 'infinitivo'), (ANT + r'(?:Pt|[Pp]art)\.' + NAO, 'particípio'), (ANT + r'(?:Imv|[Ii]mper)\.', 'imperativo'),
 (ANT + r'(?:cstr|[Cc]onstr)\.', 'construto'), (ANT + r'[Aa]bs\.', 'absoluto'), (ANT + r'[Cc]onsec\.', 'consecutivo'), (ANT + r'pass\.', 'passivo'), (r'(?<=particípio )(?:at|act)\.', 'ativo'), (ANT + r'[Jj]uss\.', 'jussivo'),
 (ANT + r'[Pp]l\.' + NAO, 'plural'), (ANT + r'(?:[Ss]g|[Ss]ing)\.', 'singular'),
 (ANT + r'Niph\.', 'Nifal'), (ANT + r'Hiph\.', 'Hifil'), (ANT + r'Pi\.', 'Piel'), (ANT + r'Pu\.', 'Pual'), (ANT + r'Hithp\.', 'Hitpael'), (ANT + r'Hoph\.', 'Hofal'),
 (r'com sufixo (?=refere-se)', 'o sufixo '), (r'(?<=pessoa )masc\.', 'masculina'), (r'(?<=pessoa )fem\.', 'feminina'), (r'com sufixo (?=[123]\.ª)', 'com sufixo de '), (r' &(?:amp;)? (?!c\.)', ' e '),
]
R = [(re.compile(a), b) for a, b in R]
VERBO = re.compile(r'\bv\. (?=(?!lugar|par\b|mar\b|ver\b|por\b)[a-zç]+(?:ar|er|ir|or|ar-se|er-se|ir-se|or-se)\b)')
def expandir(p, fim=False):
    for a, b in R:
        def f(m, b=b):
            s = b(m) if callable(b) else m.expand(b)
            if re.match(r'[A-Za-zÀ-ú]', m.string[m.end():]) and s[-1:].isalpha(): s += ' '
            return s + ('.' if fim and m.end() == len(m.string.rstrip()) and m[0].endswith('.') else '')
        p = a.sub(f, p)
    return p
def corpo(html):
    ps = re.split(r'(<[^>]*>)', html); sup = a = 0; cab = True; out = []
    for i, p in enumerate(ps):
        if p.startswith('<'):
            if re.match(r'<sup\b', p): sup += 1
            elif p.startswith('</sup'): sup -= 1
            elif re.match(r'<a\b', p): a += 1; cab = False
            elif p == '</a>': a -= 1
        elif p and not sup and not a:
            resto = [q for q in ps[i + 1:] if q and q not in ('</strong>', '</em>', '</span>')]
            prox = next((q for q in ps[i + 1:] if q), '')
            q = expandir(p, not resto or resto[0].startswith('<br'))
            if cab: q = VERBO.sub('verbo ', q)
            if prox.startswith('<span dir="rtl"'):
                q = re.sub(r'(^|[(;,—+] ?)c\. $', r'\1com ', q)
                q = re.sub(r'(?<![\w.:–-])(?<!sob )(?<!ver )(?<!v\. )(?<!acepção )(?<!cf\. )([123]) ?(m|f)\. $', lambda m: f"{m[1]}.ª pessoa {GEN[m[2]]}", q)
            if len(p.strip()) > 12: cab = cab and len(''.join(re.sub('<[^>]*>', '', x) for x in ps[:i + 1])) < 60
            p = q
        out.append(p)
    return ''.join(out)
SIG_EN = dict(zip('Gn Ex Lv Nu Dt Jos Ju Ru Ezr Ne Est Jb ψ Ps Pr Ec Ct Is Je La Ez Dn Ho Jo Am Ob Jon Mi Na Hb Zp Hg Zc Mal'.split(),
                  'Gn Êx Lv Nm Dt Js Jz Rt Ed Ne Et Jó Sl Sl Pv Ec Ct Is Jr Lm Ez Dn Os Jl Am Ob Jn Mq Na Hc Sf Ag Zc Ml'.split()))
SIG2 = {'S': 'Sm', 'K': 'Rs', 'Ch': 'Cr', 'Sm': 'Sm', 'Rs': 'Rs', 'Cr': 'Cr'}
def resumo(s):
    s = re.sub(r'\b([12]) ?(S|K|Ch|Sm|Rs|Cr) (?=\d)', lambda m: m[1] + SIG2[m[2]] + ' ', s)
    s = re.sub(r'(?<![\wÀ-ú])(' + '|'.join(sorted(SIG_EN, key=len, reverse=True)) + r') (?=\d+[:.]\d)', lambda m: SIG_EN[m[1]] + ' ', s)
    s = re.sub(r'(?<=\d):(?=\d)', '.', s); s = VERBO.sub('verbo ', expandir(s, True))
    s = re.sub(r' +([;,.)\]])', r'\1', re.sub(r'([(\[]) +', r'\1', s)).strip()
    if 140 <= len(s) and not re.search(r'[.!?)»”\]’…]$', s) and s.count(' ') > 8:  # resumo cortado no meio da frase
        t = s; k = max(t.rfind('; '), max([m.start() for m in re.finditer(r'(?<=[a-zà-ú]{4})\. |(?<=\))\. ', t) if not re.search(r'(?:acus|conj|cogn|denom|prov|orig|espec|part|segs?)$', t[:m.start()])] or [-1]), t.rfind(';—'), t.rfind(' (') if t.count('(') > t.count(')') else -1)
        if k < 40: k = t.rfind(', ')
        if k > 30: s = t[:k].rstrip(' ;,—(') + '.'
    return s
if __name__ == '__main__':
    mud, amostra = [], []
    for arq in sorted(glob.glob(os.path.join(RAIZ, 'lexicons', SIG + '-pt-batch-*.js'))):
        n = int(arq[-6:-3]); ob = carregar(n)[3]; antes = len(mud)
        for r in ob['records']:
            h, v = corpo(r['html']), resumo(r['preview'])
            if (h, v) != (r['html'], r['preview']):
                mud.append(r['ordinal']); amostra.append((r['ordinal'], compacto(r['html']), compacto(h), r['preview'], v)); r['html'], r['preview'] = h, v
        if '--gravar' in sys.argv and len(mud) > antes: salvar(n, ob)
    if '--gravar' in sys.argv and mud:
        arq = os.path.join(FICHAS_DIR, 'normalizacoes.json'); ja = json.load(open(arq)) if os.path.exists(arq) else {'nota': 'Alterações uniformes, sem mudança de sentido; não contam como revisão.', 'ordinais': []}
        ja['ordinais'] = sorted(set(ja['ordinais']) | set(mud)); json.dump(ja, open(arq, 'w'), ensure_ascii=False, indent=0)
    json.dump(amostra, open('/tmp/abreviaturas-' + SIG + '.json', 'w'), ensure_ascii=False); print('alterados', len(mud))
