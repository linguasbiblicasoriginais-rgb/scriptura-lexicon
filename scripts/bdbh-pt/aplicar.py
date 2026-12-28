"""BDB-H/PT: valida e aplica resultados de revisão.
Uso: python3 -I scripts/bdbh-pt/aplicar.py <pasta> <resultado.json> --validar [--intervalo a-b | --lista a,b,c]
     python3 -I scripts/bdbh-pt/aplicar.py <pasta> <resultado.json> --gravar <ficha.json> --fase revisao|auditoria|impresso|segunda-leitura|remissao --agente <nome>"""
import sys, os, hashlib, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
a = sys.argv; pasta, arq = a[1], a[2]; op = lambda k: a[a.index(k) + 1] if k in a else None
D = json.load(open(os.path.join(pasta, 'dados.json'))); F = D['fonte']
ID = {l[0]: l[1] for l in D['livros']}; LEMAS = set(D.get('lemas') or [f['ref'] for f in F])
TAB = os.path.join(RAIZ, 'lexicons', SIG + '-pt-destinos.js')
def ler_tab():
    t = open(TAB, encoding='utf-8').read(); i = t.index('Object.freeze({') + 14
    corpo = t[i + 1:t.rindex('})')]
    return t[:i], {int(m[1]): json.loads(m[2]) for m in re.finditer(r'^(\d+):(\[.*\]),?$', corpo, re.M)}
def gravar_tab(cab, d):
    open(TAB, 'w', encoding='utf-8').write(cab + '{\n' + ',\n'.join(
        f'{o}:' + json.dumps(d[o], ensure_ascii=False, separators=(',', ':')) for o in sorted(d)) + '\n});\n')
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
R = json.load(open(arq))['artigos']; erros = []; mods = {}; novos = {}; cab, tab = ler_tab(); fichas = []
def rec(o):
    n = (o - 1) // 100 + 1
    if n not in mods: mods[n] = carregar(n)[3]
    return n, next((r for r in mods[n]['records'] if r['ordinal'] == o), None)
vistos = set()
for x in R:
    o = x.get('o'); 
    try:
        if o in vistos: raise ValueError('artigo repetido')
        vistos.add(o); n, r = rec(o)
        if r is None: raise ValueError('artigo sem tradução')
        if x.get('r') not in ('A', 'C', 'P'): raise ValueError('r deve ser A, C ou P')
        if not x.get('nota'): raise ValueError('nota ausente')
        mud = x.get('edicoes') or x.get('refs') or x.get('resumo')
        if (x['r'] == 'A' and mud) or (x['r'] == 'C' and not mud): raise ValueError('r não combina com as mudanças')
        antes = r['html']; html = antes
        for e in x.get('edicoes') or []:
            if not e.get('por'): raise ValueError('edição sem motivo')
            html = editar(html, e['de'], e['para'])
        if [l[0] for l in links(html)] != [l[0] for l in links(F[o - 1]['html'])]: raise ValueError('sequência de links alterada')
        for alvo in re.findall(r'<a data-bdbh-impresso="1" data-ref="([^"]*)"', html):
            m = re.match(r'^(.+?) (\d+)(?::(\d+))?$', alvo)
            if alvo.startswith('BDB'):
                if alvo not in LEMAS: raise ValueError('verbete inexistente ' + alvo)
            elif not m or m[1] not in ID or m[2] not in D['uxlc'][ID[m[1]]] or (m[3] and m[3] not in D['uxlc'][ID[m[1]]][m[2]]): raise ValueError('versículo inexistente ' + alvo)
        r['html'] = html
        if x.get('resumo'): r['preview'] = x['resumo']
        if 'escaner' in x:  # conferência única no livro impresso
            e = x['escaner']
            if e.get('situacao') not in ('CONFERIDO', 'ILEGIVEL') or not isinstance(e.get('pagina'), int) or not e.get('leitura'): raise ValueError('escaner exige pagina, leitura e situacao')
            r['printed_check_status'] = e['situacao'] + '_NO_IMPRESSO'; r['printed_check_note'] = f"BDB impresso, p. {e['pagina']}: {e['leitura']}"
        elif 'impresso' in x:
            if x['impresso']: r['printed_check_status'] = 'CONFERIR_NO_IMPRESSO'; r['printed_check_note'] = x['impresso']
            else: r.pop('printed_check_status', None); r.pop('printed_check_note', None)
        elif x['r'] == 'P' and '--gravar' not in a: raise ValueError('pendência sem o campo impresso (texto do que conferir, ou "")')
        ls = links(F[o - 1]['html'])
        for q in x.get('refs') or []:
            ref, lab = ls[q['n'] - 1]; k = [l[0] for l in ls[:q['n']]].count(ref); alvo = q['alvo']; tipo = q['tipo']
            if tipo not in ('emenda', 'contexto', 'rotulo', 'versificacao', 'partida', 'falso-link', 'ausente-uxlc', 'lexico'): raise ValueError('tipo ' + tipo)
            if (alvo is None) != (tipo in ('falso-link', 'ausente-uxlc')): raise ValueError('alvo/tipo')
            if tipo == 'lexico':
                if alvo not in LEMAS: raise ValueError('verbete inexistente ' + alvo)
            elif alvo:
                m = re.match(r'^(.+?) (\d+)(?::(\d+))?$', alvo)
                if not m or m[1] not in ID or m[2] not in D['uxlc'][ID[m[1]]] or (m[3] and m[3] not in D['uxlc'][ID[m[1]]][m[2]]): raise ValueError('versículo inexistente ' + alvo)
            linhas = [l for l in tab.get(o, []) if not (l[0] == ref and l[1] == k)]
            if alvo != ref or tipo == 'versificacao': linhas.append([ref, k, lab, alvo, tipo])
            if linhas: tab[o] = linhas
            else: tab.pop(o, None)
        fichas.append(dict(x, fonte_sha=sha(F[o - 1]['html']), pt_antes=sha(antes), pt_depois=sha(html), links=len(ls)))
        novos[o] = (r, x)
    except (ValueError, KeyError, IndexError, TypeError) as e: erros.append(f'{o}: {type(e).__name__} {e}')
if op('--intervalo'):
    i, f = map(int, op('--intervalo').split('-')); falta = [int(k) for k in D['pt'] if i <= int(k) <= f and int(k) not in vistos]
    if falta: erros.append(f'faltam artigos: {sorted(falta)}')
if op('--lista'):
    falta = sorted(set(map(int, op('--lista').split(','))) - vistos)
    if falta: erros.append(f'faltam artigos: {falta}')
c = collections.Counter(x.get('r') for x in R)
if erros: print('INVALIDO'); print('\n'.join(erros)); sys.exit(1)
if '--gravar' not in a: print('VALIDO', dict(c)); sys.exit()
fase, ag = op('--fase'), op('--agente')
for o, (r, x) in novos.items():
    if fase == 'remissao': continue  # troca de destino não muda o estado editorial
    if fase in ('impresso', 'segunda-leitura'):
        if x['r'] == 'P': r['review_status'] = 'PENDENCIA_DOCUMENTADA'
        elif r.get('review_status') == 'PENDENCIA_DOCUMENTADA': r['review_status'] = 'REVISAO_E_AUDITORIA_COMBINADAS'
    elif fase == 'revisao': r['review_status'] = 'REVISAO_E_AUDITORIA_COMBINADAS' if x['r'] != 'P' else 'PENDENCIA_DOCUMENTADA'
    else: r['review_status'] = 'AUDITORIA_INDEPENDENTE' if x['r'] != 'P' else 'PENDENCIA_DOCUMENTADA'
for o, (r, x) in novos.items():
    if r['translation_status'] == 'RASCUNHO': r['translation_status'] = 'TRADUCAO_INTEGRAL'  # revisto: passa ao módulo publicado
for n, ob in mods.items(): salvar(n, ob)
gravar_tab(cab, tab)
p = op('--gravar'); os.makedirs(os.path.dirname(p), exist_ok=True)
J = json.load(open(p)) if os.path.exists(p) else {'fases': []}
J['fases'].append({'fase': fase, 'agente': ag, 'quando': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), 'resultado': dict(c), 'artigos': fichas})
json.dump(J, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GRAVADO', dict(c), p)
