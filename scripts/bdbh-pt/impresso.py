"""BDB-H/PT: pacotes de conferência no livro impresso (prefixo I), só com os artigos marcados CONFERIR_NO_IMPRESSO.
Uso: python3 -I scripts/bdbh-pt/impresso.py <pasta> <número do primeiro pacote> <artigos por pacote> [ordinais,separados,por,vírgula]
Com ordinais: conferência das formas em siríaco, árabe e etíope desses artigos, mesmo sem marca.
Artigo longo vai para <pasta>/r/imp/ORDINAL.txt; o pacote traz só a dúvida e o caminho."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
P, K, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); LONGO = 5000
D = json.load(open(os.path.join(P, 'dados.json'))); F, PT = D['fonte'], D['pt']; R = os.path.join(P, 'r')
fila = sorted(int(o) for o, r in PT.items() if r.get('printed_check_status') == 'CONFERIR_NO_IMPRESSO')
if len(sys.argv) > 4: fila = [int(x) for x in sys.argv[4].split(',')]
os.makedirs(os.path.join(R, 'imp'), exist_ok=True)
s = subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'escaner.py'), P, 'onde', *map(str, fila)], capture_output=True, text=True, check=True).stdout
pag = {int(l.split()[0]): l.rsplit(' ', 1)[1] for l in s.strip().split('\n')}
def texto(o):
    ls = links(F[o - 1]['html']); en = re.sub(r'‹(\d+)›', lambda m: f'‹{m[1]} {ls[int(m[1]) - 1][1]}›', compacto(F[o - 1]['html']))
    return f"EN {en}\nPT {compacto(PT[str(o)]['html'])}\nRESUMO {PT[str(o)]['preview']}\n"
for i in range(0, len(fila), N):
    g = fila[i:i + N]; nome = f'I{K + i // N:02d}'; lista = ','.join(map(str, g)); corpo = []
    for o in g:
        r = PT[str(o)]; t = texto(o); arq = os.path.join(R, 'imp', f'{o}.txt')
        if len(t) > LONGO: open(arq, 'w').write(t); t = f'(texto longo: procure o trecho em {arq})\n'
        corpo.append(f"### {o} {F[o - 1]['headword']}, perto da p. {pag[o]}\nDÚVIDA {r.get('printed_check_note') if len(sys.argv) < 5 else 'conferir com o livro cada forma em siríaco, árabe ou etíope e a glosa que a acompanha'}\n" + (f"ESTADO pendência documentada\n" if r['review_status'] == 'PENDENCIA_DOCUMENTADA' else '') + t)
    open(os.path.join(R, nome + '.txt'), 'w').write(f'PEDIDO: conferência no impresso {nome}\nSaída: {R}/{nome}.json\nValidar: python3 -I scripts/bdbh-pt/aplicar.py {P} {R}/{nome}.json --validar --lista {lista}\n\n' + '\n'.join(corpo))
    print(nome, len(g), sum(map(len, corpo)))
