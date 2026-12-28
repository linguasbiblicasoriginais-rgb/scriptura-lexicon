"""BDB-H/PT: normalizações de texto uniformes em toda a tradução (publicada e rascunhos).
Uso: python3 -I scripts/bdbh-pt/normalizar.py [bdba] [--gravar]
Só toca o texto fora de etiquetas HTML e, nas siglas de línguas, fora de sobrescritos (títulos de obras).
Regista ordinais alterados em auditoria/bdbh-pt/normalizacoes.json."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
import glob, collections

LINGUA = [  # fora de sobrescritos
    (r'\b(?:hebr\. pós-bíblico|heb\. pós-bíblico|neo-hebraico|hebr?\. novo|novo hebraico|hebraico novo|NH|HN)\b', 'hebraico pós-bíblico'),
    (r'\b(?:BH|HB)\b(?!\^)', 'hebraico bíblico'),
]
SIGLAS = [(r'𝔗 (?=(?:siríaco|hebraico|aramaico|árabe)\b)', '𝔗, ')]  # duas fontes em lista, não "Targum siríaco"
GERAL = SIGLAS + [(r'\b2nd ed\.', '2.ª ed.'), (r'\b3rd ed\.', '3.ª ed.')]
# "proposes" da fonte digital é má expansão de prop. = "propriamente"
PROP = {6594: 'propõe-se', 6740: 'propõe', 6742: 'propõe', 6883: 'propõe-se', 6949: 'propõe', 6976: 'propõe', 6986: 'propõe',
        6992: 'propõe', 7403: 'propõe', 7438: 'propõe', 7441: 'propõe-se', 7493: 'propõe-se', 7904: 'propõe', 7954: 'propõe',
        7957: 'propõe', 8118: 'propõe', 8455: 'propõe', 8765: 'propõe', 8818: 'propõe', 8902: 'propõe'}
PONTUAL = {1252: [('por Jeová', 'por YHWH')], 4514: [('Jeová', 'YHWH')], 8194: [('propõe também', 'proposto também')]}

def aplicar(o, html, resumo=False):
    novo, sup = [], 0
    for p in re.split(r'(<[^>]*>)', html):
        if p.startswith('<'):
            if re.match(r'<sup\b', p): sup += 1
            elif p.startswith('</sup'): sup -= 1
        else:
            for a, b in GERAL + ([] if sup else LINGUA): p = re.sub(a, b, p)
        novo.append(p)
    s = ''.join(novo)
    if ARAM: return s
    if o in PROP: s = re.sub(r'\b' + PROP[o] + r'\b(?! \()', 'propriamente', s, count=1)
    for a, b in PONTUAL.get(o, []): s = s.replace(a, b)
    return s

if __name__ == '__main__':
    lotes = {int(os.path.basename(a)[14:17]) for a in glob.glob(os.path.join(RAIZ, 'lexicons', f'{SIG}-pt-batch-*.js'))}
    lotes |= {int(os.path.basename(a)[:3]) for a in glob.glob(os.path.join(RAIZ, 'auditoria', f'{SIG}-pt', 'rascunhos', '*.json'))}
    mudados = []
    for n in sorted(lotes):
        ob = carregar(n)[3]; antes = len(mudados)
        for r in ob['records']:
            h, v = aplicar(r['ordinal'], r['html']), aplicar(r['ordinal'], r['preview'])
            if (h, v) != (r['html'], r['preview']):
                mudados.append(r['ordinal'])
                if '--gravar' not in sys.argv and len(mudados) % 60 == 1: print(r['ordinal'], compacto(h)[:160])
                r['html'], r['preview'] = h, v
        if '--gravar' in sys.argv and len(mudados) > antes: salvar(n, ob)
    if '--gravar' in sys.argv and mudados:
        arq = os.path.join(RAIZ, 'auditoria', f'{SIG}-pt', 'normalizacoes.json')
        ja = json.load(open(arq)) if os.path.exists(arq) else {'nota': 'Alterações uniformes, sem mudança de sentido; não contam como revisão.', 'ordinais': []}
        ja['ordinais'] = sorted(set(ja['ordinais']) | set(mudados))
        json.dump(ja, open(arq, 'w'), ensure_ascii=False, indent=0)
    print('alterados', len(mudados))
