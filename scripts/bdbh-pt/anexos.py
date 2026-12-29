"""Anexos do dossiê: divergências de destino e menções Ketiv/Qere, das duas seções.
uso: python3 -I scripts/bdbh-pt/anexos.py PASTA_HEBRAICO PASTA_ARAMAICO  (pastas geradas por extrair.js)"""
import csv, json, os, re, sys, collections
NOTA = {'emenda': 'número ou livro errado na fonte digital', 'contexto': 'destino deduzido do contexto', 'rotulo': 'rótulo da fonte diverge do link', 'versificacao': 'numeração do BDB diferente da do UXLC',
        'partida': 'citação partida pela fonte', 'falso-link': 'número que não é citação', 'ausente-uxlc': 'versículo que o UXLC não traz', 'lexico': 'remissão a verbete do próprio BDB'}
div = csv.writer(open('relatorios/BDB-PT-DIVERGENCIAS.csv', 'w', newline='', encoding='utf-8')); div.writerow(['secao', 'ordinal', 'verbete', 'link_da_fonte', 'ocorrencia', 'texto_na_fonte', 'destino_verificado', 'tipo', 'explicacao'])
kq = csv.writer(open('relatorios/BDB-PT-KETIV-QERE.csv', 'w', newline='', encoding='utf-8')); kq.writerow(['secao', 'ordinal', 'verbete', 'mencoes_na_fonte', 'mencoes_na_traducao', 'contexto_em_portugues'])
RX = re.compile(r'\b(?:Kt|Qr|K(?:e|ᵉ)?th(?:ibh|iv)|Ketiv|Kethiv|Q(?:e|ᵉ)?r[eê]|Qerê?)\b')
limpo = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]*>', '', h))
for s, pasta, tab in (('H', sys.argv[1], 'bdbh'), ('A', sys.argv[2], 'bdba')):
    D = json.load(open(os.path.join(pasta, 'dados.json'))); F = D['fonte']; P = D['pt']; c = collections.Counter(); art = set()
    for m in re.finditer(r'^(\d+):(\[.*\]),?$', open(f'lexicons/{tab}-pt-destinos.js', encoding='utf-8').read(), re.M):
        for ref, n, rot, alvo, tipo in json.loads(m[2]):
            div.writerow([s, m[1], F[int(m[1])-1]['ref'], ref, n, rot, alvo or '', tipo, NOTA[tipo]]); c[tipo] += 1; art.add(m[1])
    a = b = v = 0
    for i, f in enumerate(F, 1):
        x, y = limpo(f['html']), limpo(P[str(i)]['html']); nx, ny = len(RX.findall(x)), len(RX.findall(y))
        if nx or ny:
            a += nx; b += ny; v += 1
            kq.writerow([s, i, f['ref'], nx, ny, ' … '.join(y[max(0, m.start()-40):m.end()+30].strip() for m in list(RX.finditer(y))[:6])])
    print(s, dict(c), 'artigos', len(art), '| KQ fonte', a, 'pt', b, 'artigos', v)
