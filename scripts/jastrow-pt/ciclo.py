"""Jastrow pt-BR: condução do trabalho. Uso (na raiz do repositório), PASTA = área de trabalho fora do repositório:
  python3 -I scripts/jastrow-pt/ciclo.py plano                    cria o plano de pacotes (uma vez)
  python3 -I scripts/jastrow-pt/ciclo.py preparar PASTA T|R|A n   gera os n próximos pacotes da fase
  python3 -I scripts/jastrow-pt/ciclo.py validar PASTA NOME       confere a saída NOME.out
  python3 -I scripts/jastrow-pt/ciclo.py gravar PASTA             grava todas as saídas válidas ainda não gravadas
  python3 -I scripts/jastrow-pt/ciclo.py estado                   mostra e atualiza os indicadores
T = tradução; R = revisão por agente que não traduziu; A = auditoria por agente que não traduziu nem revisou."""
import sys, os, json, re, glob, pickle, hashlib, datetime, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *; from frases import auto, CLASSE
PLANO = os.path.join(FICHAS, 'plano.json'); ALVO = 70000
INGLES = re.compile(r"(?<![\w’'])(?:the|of|and|which|with|from|that|this|his|their|them|was|were|been|not|they|she|but|by|same|read|next|some|also|when|who|whose|what|into|upon|on|it|you|your|thou|thy|shall|will|would|has|have|had|if|word|see|other|only|one’s|another|because|between|is|to|in|at|an|or|ch|fr|cmp|opp|preced|oth|sq|beg|bot|wds)(?![\w’'])")
sha = lambda x: hashlib.sha256(x.encode()).hexdigest()
def verbetes():
    c = '/tmp/jastrow-verbetes.pkl'; n = os.path.getmtime(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'comum.py'))
    if os.path.exists(c) and os.path.getmtime(c) > n: return pickle.load(open(c, 'rb'))
    V = collections.OrderedDict()
    for r in fonte(): v = verbete(r); v['lote'] = r['lote']; v['sha'] = r['sha']; V[v['id']] = v
    pickle.dump(V, open(c + str(os.getpid()), 'wb')); os.replace(c + str(os.getpid()), c); return V
def arq(lote): return os.path.join(PT_DIR, f'lote-{lote}.json')
def ler_pt(lote):
    return json.load(open(arq(lote), encoding='utf-8')) if os.path.exists(arq(lote)) else {}
def gravar_pt(lote, d, V):
    os.makedirs(PT_DIR, exist_ok=True); d = {k: d[k] for k in sorted(d, key=lambda k: V[k]['o'])}
    with open(arq(lote), 'w', encoding='utf-8') as f:
        f.write('{\n' + ',\n'.join(json.dumps(k) + ': ' + json.dumps(x, ensure_ascii=False) for k, x in d.items()) + '\n}\n')
def fichas():
    return {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(FICHAS, '[TRA][0-9]*.json'))}
def classe(v): return CLASSE.get(v['classe'], v['classe'])
def problemas(l, t):
    p, e = [], l['esq']; nu = lambda x: re.sub(r'\{\d+\}', '', x)
    if sorted(re.findall(r'\{\d+\}', e)) != sorted(re.findall(r'\{\d+\}', t)): 
        a, b = collections.Counter(re.findall(r'\{\d+\}', e)), collections.Counter(re.findall(r'\{\d+\}', t)); p.append(f'marcadores: faltam {list((a-b))} sobram {list((b-a))}')
    for c in '_^([': 
        if nu(e).count(c) != nu(t).count(c): p.append(f'"{c}": {nu(e).count(c)} na fonte, {nu(t).count(c)} na tradução')
    if sorted(re.findall(r'\d', nu(e))) != sorted(re.findall(r'\d', nu(t))): p.append('algarismos diferentes da fonte')
    if re.search(rf'[{HB}\u0370-\u03ff\u1f00-\u1fff\u0600-\u074f]', t): p.append('escrita original fora de marcador')
    if '\ufffd' in t: p.append('U+FFFD')
    return p
def alertas(l, t):
    p = []; nu = re.sub(r'\{\d+\}', ' ', t); w = sorted(set(INGLES.findall(nu)))
    if w: p.append('inglês? ' + ' '.join(w))
    a, b = len(re.sub(r'\{\d+\}', '', l['esq'])), len(nu)
    if a > 80 and not 0.62 < b / a < 1.9: p.append(f'tamanho {b}/{a}')
    return p
def erros_verbete(v, x, livres=()):
    p = []
    if not x.get('s', '').strip() or len(x['s']) > 170: p.append('S ausente ou longo demais')
    elif re.search(rf'[{HB}]|\{{', x['s']): p.append('S com hebraico ou marcador')
    if len(x['l']) != len(v['linhas']): return p + [f"{len(x['l'])} linhas, esperadas {len(v['linhas'])}"]
    for i, (l, t) in enumerate(zip(v['linhas'], x['l']), 1):
        p += [f'linha {i}: {q}' for q in problemas(l, t)]
        p += [f'linha {i}: {q}' for q in alertas(l, t) if q.startswith('inglês') and not set(q[8:].split()) <= set(livres)]
    return p
def automatico(v):
    ls = [auto(l['esq']) for l in v['linhas']]
    if any(x is None for x in ls) or not ls: return None
    c = classe(v); return {'s': (c + '; ' if c else '') + 'remissão', 'l': ls, 't': 'tabela'}
def saida_T(txt):
    out, k = collections.OrderedDict(), None
    for n, ln in enumerate(txt.split('\n'), 1):
        ln = ln.rstrip()
        if not ln: continue
        if ln[0] == '#': k = ln[1:].split()[0]; out[k] = {'s': '', 'l': []}
        elif k is None: raise ValueError(f'linha {n} antes do primeiro #')
        elif ln.startswith('S '): out[k]['s'] = ln[2:].strip()
        elif ln.startswith('- ') or ln == '-': out[k]['l'].append(ln[2:].strip())
        elif ln.startswith('? '): out[k]['q'] = (out[k].get('q', '') + ' ' + ln[2:].strip()).strip()
        else: raise ValueError(f'linha {n} não reconhecida: {ln[:60]}')
    return out
def saida_C(txt):
    out, k = collections.OrderedDict(), None
    for n, ln in enumerate(txt.split('\n'), 1):
        ln = ln.strip()
        if not ln: continue
        m = re.match(r'([CP]) ([A-Z]\d{5}) ?(.*)', ln)
        if re.fullmatch(r'A( [A-Z]\d{5})+', ln):
            for i in ln.split()[1:]:
                if i in out: raise ValueError(f'{i} repetido')
                out[i] = {'r': 'A'}
            k = None
        elif m:
            k = m.group(2)
            if k in out: raise ValueError(f'{k} repetido')
            out[k] = {'r': m.group(1), 'm': m.group(3), 'e': []}
        elif k and ln.startswith('S '): out[k]['s'] = ln[2:].strip()
        elif k and ln.startswith('? '): out[k]['q'] = ln[2:].strip()
        elif k and re.match(r'\d+ = ', ln): a, b = ln.split(' = ', 1); out[k]['e'].append([int(a), None, b.strip()])
        elif k and re.match(r'\d+ .*=>', ln): a, b = ln.split(' ', 1); d, p = b.split('=>', 1); out[k]['e'].append([int(a), d.strip(), p.strip()])
        else: raise ValueError(f'linha {n} não reconhecida: {ln[:70]}')
    return out
def aplicar(v, x, c):
    y = dict(x); y['l'] = list(x['l']); p = []
    if 's' in c: y['s'] = c['s']
    if 'q' in c: y['q'] = c['q']
    if y.get('q') == '-': del y['q']
    for i, d, n in c.get('e', []):
        if not 1 <= i <= len(y['l']): p.append(f'linha {i} não existe'); continue
        if d is None: y['l'][i-1] = n
        elif y['l'][i-1].count(d) != 1: p.append(f'linha {i}: trecho aparece {y["l"][i-1].count(d)} vezes: {d[:50]}')
        else: y['l'][i-1] = y['l'][i-1].replace(d, n)
    if c['r'] == 'C' and y == x and not p: p.append('C sem mudança')
    return y, p
def plano():
    return json.load(open(PLANO, encoding='utf-8'))
def ids_do(nome, V, P): 
    a, b = P[int(nome[1:]) - 1]; ks = list(V); return ks[a-1:b]
def conferir(pasta, nome, V, P):
    """(dados, erros) da saída NOME.out"""
    txt = open(os.path.join(pasta, nome + '.out'), encoding='utf-8').read(); ids = ids_do(nome, V, P); er = []
    try: d = saida_T(txt) if nome[0] == 'T' else saida_C(txt)
    except ValueError as e: return None, [str(e)]
    if nome[0] == 'T':
        esp = [i for i in ids if automatico(V[i]) is None and V[i]['linhas']]
        for i in d: 
            if i in V: 
                liv = re.search(r'manter: ?([\w ’]+)', d[i].get('q', '')); er += [f'{i} {q}' for q in erros_verbete(V[i], d[i], liv.group(1).split() if liv else ())]
    else:
        esp = ids; pt = {}
        for i in ids:
            if V[i]['lote'] not in pt: pt[V[i]['lote']] = ler_pt(V[i]['lote'])
        for i, c in d.items():
            if i not in ids: continue
            y, p = aplicar(V[i], pt[V[i]['lote']][i], c); er += [f'{i} {q}' for q in p]
            if c['r'] != 'A' and not p:
                liv = re.search(r'manter: ?([\w ’]+)', c['m'] + ' ' + y.get('q', '')); er += [f'{i} {q}' for q in erros_verbete(V[i], y, liv.group(1).split() if liv else ())]
            if c['r'] != 'A' and len(c['m']) < 4: er.append(f'{i} falta o motivo')
            d[i]['y'] = y
    fal = [i for i in esp if i not in d]; sob = [i for i in d if i not in esp]
    if fal: er.append(f'faltam {len(fal)} verbetes: {" ".join(fal[:12])}')
    if sob: er.append(f'fora do pacote: {" ".join(sob[:12])}')
    return d, er
def main():
    cmd = sys.argv[1]; V = verbetes()
    if cmd == 'plano':
        if os.path.exists(PLANO): raise SystemExit('o plano já existe')
        os.makedirs(FICHAS, exist_ok=True); P, ini, soma = [], 1, 0
        for v in V.values():
            t = 0 if automatico(v) else sum(len(l['vis']) for l in v['linhas']) + 40
            if soma and soma + t > ALVO: P.append([ini, v['o'] - 1]); ini, soma = v['o'], 0
            soma += t
        P.append([ini, len(V)]); json.dump(P, open(PLANO, 'w')); print(len(P), 'pacotes'); return
    P = plano(); F = fichas()
    if cmd == 'preparar':
        pasta, fase, n = sys.argv[2], sys.argv[3], int(sys.argv[4]); os.makedirs(pasta, exist_ok=True)
        pt0 = pickle.load(open(os.path.join(pasta, 'pt0.pkl'), 'rb')) if os.path.exists(os.path.join(pasta, 'pt0.pkl')) else {}
        antes = {'T': None, 'R': 'T', 'A': 'R'}[fase]
        for k in range(1, len(P) + 1):
            nome = f'{fase}{k:03d}'
            if n <= 0: break
            if nome in F or os.path.exists(os.path.join(pasta, nome + '.txt')) or (antes and f'{antes}{k:03d}' not in F): continue
            ids = ids_do(nome, V, P); doc = 'INSTRUCOES-TRADUCAO.md' if fase == 'T' else 'INSTRUCOES-CONFERENCIA.md'
            o = [f'PACOTE {nome}: {dict(T="tradução", R="revisão", A="auditoria independente")[fase]}. Instruções: {RAIZ}/scripts/jastrow-pt/{doc}', f'Saída: {pasta}/{nome}.out',
                 f'Validar: python3 -I {RAIZ}/scripts/jastrow-pt/ciclo.py validar {pasta} {nome}', '']
            pt = {}; c = 0
            for i in ids:
                v = V[i]; cab = f"#{i} {' / '.join(x.rstrip(',') for x in v['lemas'])} {v['hw']} {v['classe']}".rstrip()
                if fase == 'T':
                    if automatico(v) or not v['linhas']: continue
                    o.append(cab); a = pt0.get(i)
                    if a and a['g'] and not a['mt'] and not a['h']: o.append('S ' + a['g'])
                    if a and a['h']: o.append('H ' + re.sub(r'\s+', ' ', re.sub('<[^>]*>', '', a['h'])))
                    o += [f"-{'[' + (l['tronco'] + ' ' + l['num']).strip() + ']' if l['tronco'] or l['num'] else ''} {l['vis']}" for l in v['linhas']]
                else:
                    if v['lote'] not in pt: pt[v['lote']] = ler_pt(v['lote'])
                    x = pt[v['lote']][i]; o += [cab, 'S ' + x['s']]
                    if x.get('q'): o.append('? ' + x['q'])
                    for l, t in zip(v['linhas'], x['l']):
                        o += [f"-{'[' + (l['tronco'] + ' ' + l['num']).strip() + ']' if l['tronco'] or l['num'] else ''} {l['vis']}", '= ' + t] + ['! ' + q for q in alertas(l, t)]
                c += 1
            s = '\n'.join(o) + '\n'; open(os.path.join(pasta, nome + '.txt'), 'w', encoding='utf-8').write(s); print(nome, c, 'verbetes', len(s)); n -= 1
    elif cmd == 'validar':
        d, er = conferir(sys.argv[2], sys.argv[3], V, P)
        print('VALIDO' if not er else f'{len(er)} ERROS\n' + '\n'.join(er[:60])); sys.exit(bool(er))
    elif cmd == 'gravar':
        pasta = sys.argv[2]; agora = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
        for f in sorted(glob.glob(os.path.join(pasta, '[TRA][0-9]*.out'))):
            nome = os.path.basename(f)[:-4]
            if nome in F: continue
            d, er = conferir(pasta, nome, V, P)
            if er: print(nome, len(er), 'erros;', er[0]); continue
            ids = ids_do(nome, V, P); pt = {}; fic = {'pacote': nome, 'fase': {'T': 'traducao', 'R': 'revisao', 'A': 'auditoria'}[nome[0]], 'agente': f'agente-{nome}', 'gravado': agora, 'registros': {}}
            for i in ids:
                v = V[i]; L = v['lote']
                if L not in pt: pt[L] = ler_pt(L)
                if nome[0] == 'T':
                    if i in d: x = d[i]
                    else: x = automatico(v) or {'s': 'remissão', 'l': [], 't': 'tabela'}
                    pt[L][i] = x; fic['registros'][i] = {'r': 'T' if i in d else 'tabela', 'f': v['sha'][:16], 'p': sha(json.dumps([x['s'], x['l']], ensure_ascii=False))[:16]}
                else:
                    c = d[i]; y = c.pop('y'); x = pt[L][i]; r = {'r': c['r'], 'f': v['sha'][:16], 'p': sha(json.dumps([y['s'], y['l']], ensure_ascii=False))[:16]}
                    if c['r'] != 'A':
                        r['motivo'] = c['m']; r['mudou'] = [[k + 1, a, b] for k, (a, b) in enumerate(zip(x['l'], y['l'])) if a != b] + ([['S', x['s'], y['s']]] if x['s'] != y['s'] else [])
                    if c['r'] == 'P': y['p'] = c['m']
                    elif nome[0] == 'A' : y.pop('p', None)
                    pt[L][i] = y; fic['registros'][i] = r
            for L, x in pt.items(): gravar_pt(L, x, V)
            json.dump(fic, open(os.path.join(FICHAS, nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
            print(nome, 'gravado', dict(collections.Counter(x['r'] for x in fic['registros'].values())))
    elif cmd == 'estado':
        e = {'denominador': len(V), 'pacotes': len(P)}
        for k, n in (('T', 'traduzidos'), ('R', 'revisados'), ('A', 'auditados')):
            G = [f for x, f in F.items() if x[0] == k]; e[n] = sum(len(g['registros']) for g in G); e['pacotes_' + k] = len(G)
            c = collections.Counter(r['r'] for g in G for r in g['registros'].values()); e['resultado_' + k] = dict(c)
        p = os.path.join(RAIZ, 'lexicons', 'jastrow-progress.json'); J = json.load(open(p, encoding='utf-8')); J['edicao_integral_pt'] = dict(e, atualizado=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), retomada='scripts/jastrow-pt/ciclo.py')
        json.dump(J, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(p, 'a').write('\n'); print(json.dumps(e, ensure_ascii=False))
if __name__ == '__main__': main()
