"""BDB-H/PT: lista os artigos marcados para conferência no livro impresso.
Uso: python3 -I scripts/bdbh-pt/fila-impresso.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
import glob
total = 0
for arq in sorted(glob.glob(os.path.join(RAIZ, 'lexicons', SIG + '-pt-batch-*.js'))):
    ob = carregar(int(arq[-6:-3]))[3]
    for r in ob['records']:
        if r.get('printed_check_status') == 'CONFERIR_NO_IMPRESSO':
            total += 1; print(r['ordinal'], r['headword'], '|', r['printed_check_note'])
print('Total:', total)
