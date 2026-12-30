"""Extrai os "Addenda et Corrigenda" do XML autenticado para lexicons/jastrow-addenda-fonte.json.
Uso: python3 -I scripts/jastrow-pt/addenda.py CAMINHO/Jastrow-full.xml
Cada artigo vira um registro no formato da fonte (IDs Z00001…), sem alterar o texto; a marca * de artigo adicional fica em "novo"."""
import sys, re, json, hashlib
HB = r'\u0590-\u05ff\ufb1d-\ufb4f'
dados = open(sys.argv[1], 'rb').read(); h = hashlib.sha256(dados).hexdigest(); s = dados.decode('utf-8').replace('\r\n', '\n')
assert h == '7361ffd1ffe3594092976ebceeb87dc8eac60fbbc9b91693e1aa9102a478d8d2', 'fonte diferente da autenticada'
b = s[s.find('<back'):s.find('<table', s.find('<back'))]; out = []; pag = ''
for m in re.finditer(r'<p>(.*?)</p>', b, re.S):
    x = m.group(1)
    inicio = pag
    for q in re.finditer(r'<pgbrk id="(\w+)"\s*/>', x): pag = q.group(1)
    if re.match(r'\s*<pgbrk', x): inicio = pag
    x = re.sub(r'\n', '', x); t = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', x)).strip()
    if t.startswith('Addenda et') or t.startswith('(Articles marked'): continue
    if t == 'Index': break
    y = re.sub(r'^\s*(?:<pgbrk[^>]*/>)?\s*', '', x)
    k = re.match(rf'(\*?)\s*([\[(]?)([{HB}][{HB}\u0307\'’‘"״׳\- ]*[{HB}׳’]|[{HB}])((?: [IVX]+)?)', y)
    if not k:
        out[-1]['corpo'].append(y); continue
    lema = k.group(3).strip(); hw = k.group(4).strip()
    out.append({'novo': bool(k.group(1)), 'lema': lema, 'hw': hw, 'corpo': [k.group(2) + y[k.end():]], 'pagina': inicio})
recs = []
for n, r in enumerate(out, 1):
    i = f'Z{n:05d}'
    xml = f'<entry id="{i}"><head-word>{r["lema"]}</head-word>' + (f'<hw-number>{r["hw"]}</hw-number>' if r['hw'] else '') + '<senses>' + ''.join(f'<sense><definition>{c}</definition></sense>' for c in r['corpo']) + '</senses></entry>'
    recs.append({'ordinal': 32512 + n, 'source_xml': xml, 'novo': r['novo'], 'pagina': r['pagina']})
json.dump({'fonte': 'Jastrow-full.xml, <back>, Addenda et Corrigenda', 'sha256_xml': h, 'records': recs}, open('lexicons/jastrow-addenda-fonte.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(recs), sum(r['novo'] for r in recs), 'novos;', sum(len(r['corpo']) - 1 for r in out), 'parágrafos de continuação')
