"""BDB-H/PT: condução das rodadas de revisão (L) e auditoria separada (A).
Uso: python3 -I scripts/bdbh-pt/rodada.py gravar <pasta> <NOME> [...]        aplica <pasta>/r/NOME.json (L revisão, A auditoria, I impresso, K segunda leitura)
     python3 -I scripts/bdbh-pt/rodada.py preparar <pasta> <n>               gera os n próximos pacotes L e todos os A pendentes
     python3 -I scripts/bdbh-pt/rodada.py estado <pasta>                     atualiza os indicadores do progresso
<pasta> contém dados.json (extrair.js); a rodada usa a subpasta r/."""
import sys, os, glob, subprocess, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
cmd, pasta, resto = sys.argv[1], sys.argv[2], sys.argv[3:]
AQUI = os.path.dirname(os.path.abspath(__file__)); FICHAS = FICHAS_DIR; R = os.path.join(pasta, 'r')
os.makedirs(R, exist_ok=True)
def rodar(*a): return subprocess.run([sys.executable, '-I', os.path.join(AQUI, a[0]), *a[1:]], capture_output=True, text=True)
def fases():
    for arq in sorted(glob.glob(os.path.join(FICHAS, '*.json'))):
        d = json.load(open(arq))
        if isinstance(d, dict):
            for f in d.get('fases', []): yield os.path.basename(arq)[:-5], f
def situacao():
    rev, aud = {}, {}
    for nome, f in fases():
        if f['fase'] in ('impresso', 'segunda-leitura') or nome[0] == 'S': continue  # S: só remissões a homônimos
        for x in f['artigos']: (aud if f['fase'] == 'auditoria' else rev).setdefault(x['o'], []).append(x['r'])
    return rev, aud
if cmd == 'gravar':
    for nome in resto:
        p = os.path.join(FICHAS, nome + '.json')
        if os.path.exists(p): print(nome, 'já gravado'); continue
        fase, papel = {'A': ('auditoria', 'auditor-'), 'I': ('impresso', 'conferente-'), 'K': ('segunda-leitura', 'auditor-'), 'S': ('remissao', 'revisor-')}.get(nome[0], ('revisao', 'revisor-'))
        s = rodar('aplicar.py', pasta, os.path.join(R, nome + '.json'), '--gravar', p, '--fase', fase, '--agente', papel + nome)
        print(nome, (s.stdout + s.stderr).strip()[-300:])
elif cmd == 'preparar':
    D = json.load(open(os.path.join(pasta, 'dados.json'))); F, PT = D['fonte'], D['pt']; rev, aud = situacao()
    nomes = {n for n, _ in fases()}; feitos = []
    def pacote(nome, a, b, alcance, extra=''):
        arq = os.path.join(R, nome + '.txt'); s = rodar('pacote.py', pasta, a, b, arq)
        if s.returncode: raise SystemExit(s.stderr)
        t = open(arq, encoding='utf-8').read()
        cab = (f'PEDIDO: {"AUDITORIA independente" if nome[0] == "A" else "revisão"} {nome}\nSaída: {R}/{nome}.json\n'
               f'Validar (na raiz do repositório): python3 -I scripts/bdbh-pt/aplicar.py {pasta} {R}/{nome}.json --validar {alcance}\n{extra}\n')
        open(arq, 'w', encoding='utf-8').write(cab + t); feitos.append((nome, len(t)))
    tam = lambda o: len(compacto(F[o - 1]['html'])) + len(compacto(PT[str(o)]['html']))
    fila = [o for o in sorted(rev) if o not in aud and (any(r != 'A' for r in rev[o]) or (not ARAM and o <= 8920 and PT[str(o)].get('translator'))  # retidos
            or len(re.sub('<[^>]*>', '', F[o - 1]['html'])) >= 1500 or len(links(F[o - 1]['html'])) >= 40)]
    pend = {}
    for nome, f in fases():
        for x in f['artigos']:
            if x['r'] == 'P': pend[x['o']] = x['nota']
    k = max([int(n[1:]) for n in nomes if re.fullmatch(r'A\d+', n)] or [0])
    grupo, soma = [], 0
    def fecha():
        global k, grupo, soma
        if not grupo: return
        k += 1; l = ','.join(map(str, grupo))
        pacote(f'A{k:02d}', l, '-', '--lista ' + l, ''.join(f'Pendência conhecida, artigo {o}: {pend[o]}\n' for o in grupo if o in pend))
        grupo, soma = [], 0
    for o in fila:
        if soma + tam(o) > 60000: fecha()
        grupo.append(o); soma += tam(o)
    fecha(); n = 0
    i = 0
    for i, p in enumerate(json.load(open(os.path.join(FICHAS, 'plano-retrospectiva.json'))), 1):
        if n >= int(resto[0]): break
        if f'L{i:03d}' in nomes: continue
        n += 1; t = ','.join(str(o) for o in range(p[0], p[1] + 1) if str(o) in PT and PT[str(o)]['translation_status'] != 'RASCUNHO')
        pacote(f'L{i:03d}', t, '-', '--lista ' + t)
    # Depois do plano: rascunhos (retidos e inéditos) ainda sem revisão, agrupados por tamanho.
    k = max([int(m[1:]) for m in nomes if re.fullmatch(r'L\d+', m)] + [i]); lotes, soma = [[]], 0
    for o in sorted(int(x) for x, r in PT.items() if r['translation_status'] == 'RASCUNHO' and int(x) not in rev):
        if lotes[-1] and soma + tam(o) > 60000: lotes.append([]); soma = 0
        lotes[-1].append(o); soma += tam(o)
    for l in lotes[:int(resto[0]) - n] if lotes[0] else []:
        k += 1; t = ','.join(map(str, l)); pacote(f'L{k:03d}', t, '-', '--lista ' + t)
    for x in feitos: print(*x)
elif cmd == 'estado':
    rev, aud = situacao(); tot = TOTAL; pct = lambda n, d: round(100 * n / d, 2)
    marc = pend = trad = 0; vistos = 0
    for arq in glob.glob(os.path.join(RAIZ, 'lexicons', SIG + '-pt-batch-*.js')):
        n = int(arq[-6:-3]); ob = carregar(n)[3]; antes = json.dumps(ob)
        for r in ob['records']:  # os campos herdados acompanham as fichas; integração em produção só muda com o PR
            if r['translation_status'] == 'RASCUNHO': continue
            if r.get('review_status') == 'REVISAO_E_AUDITORIA_COMBINADAS' and r['ordinal'] in aud: r['review_status'] = 'AUDITORIA_INDEPENDENTE'
            r['audit_status'] = {'AUDITORIA_INDEPENDENTE': 'CONCLUIDA_INDEPENDENTE', 'REVISAO_E_AUDITORIA_COMBINADAS': 'CONCLUIDA_COMBINADA'}.get(r.get('review_status'), 'CONCLUIDA_COM_PENDENCIA' if r.get('review_status') else 'BLOQUEADA')
            r['publication_status'] = 'PUBLICADO_ORIGEM'
        if json.dumps(ob) != antes: salvar(n, ob)
        for r in ob['records']:
            if r['translation_status'] == 'RASCUNHO': continue
            trad += 1; marc += r.get('printed_check_status') == 'CONFERIR_NO_IMPRESSO'; pend += r.get('review_status') == 'PENDENCIA_DOCUMENTADA'
    ras = sum(len(json.load(open(a, encoding='utf-8'))) for a in glob.glob(os.path.join(FICHAS, 'rascunhos', '*.json')))
    p = os.path.join(RAIZ, 'lexicons', SIG + '-pt-progress.json'); J = json.load(open(p)) if os.path.exists(p) else {}
    planos = json.load(open(os.path.join(FICHAS, 'plano-retrospectiva.json'))); nomes = {n for n, _ in fases()}
    prox = next((q[0] for i, q in enumerate(planos, 1) if f'L{i:03d}' not in nomes), None)
    J['retrospectiva'] = {'atualizado': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'denominador': tot, 'traduzidos': trad, 'traduzidos_pct': pct(trad, tot),
        'rascunhos_a_rever': ras, 'revisao_combinada': len(rev), 'revisao_combinada_pct_dos_traduzidos': pct(len(rev), trad), 'revisao_combinada_pct_do_total': pct(len(rev), tot),
        'auditoria_independente': len(aud), 'pendencia_documentada': pend, 'conferir_no_impresso': marc,
        'criterio_de_complexidade': 'fonte com 1.500 caracteres ou mais, ou 40 links ou mais',
        'proximo_ordinal': prox, 'fichas': f'auditoria/{SIG}-pt/',
        'retomada': 'node scripts/bdbh-pt/extrair.js PASTA' + (' bdba' if ARAM else '') + ' && python3 -I scripts/bdbh-pt/rodada.py preparar PASTA 10'}
    json.dump(J, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(p, 'a').write('\n')
    print(json.dumps(J['retrospectiva'], ensure_ascii=False))
