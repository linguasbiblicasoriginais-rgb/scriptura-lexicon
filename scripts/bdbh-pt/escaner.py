"""BDB-H/PT: páginas do livro impresso (pasta de Nelson no Google Drive), fora do repositório.
Uso: python3 -I scripts/bdbh-pt/escaner.py <pasta> onde <ordinal> [...]     estima a página impressa do artigo
     python3 -I scripts/bdbh-pt/escaner.py <pasta> baixar <página impressa>  salva a página inteira reduzida e seis recortes
<pasta>/esc/pag.json relaciona o número do arquivo (página impressa + 20) ao identificador no Drive."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import *
pasta, cmd, resto = sys.argv[1], sys.argv[2], sys.argv[3:]; E = os.path.join(pasta, 'esc'); INI, FIM = (1078, 1118) if ARAM else (1, 1077)
if cmd == 'onde':
    import glob
    F = json.load(open(os.path.join(pasta, 'dados.json')))['fonte']; ac, s = [], 0
    for f in F: ac.append(s); s += len(re.sub('<[^>]*>', '', f['html'])) + 40
    pontos = {0: INI, s: FIM}  # páginas já localizadas em conferências anteriores
    for arq in glob.glob(os.path.join(RAIZ, 'auditoria', f'{SIG}-pt', 'I*.json')):
        for fase in json.load(open(arq))['fases']:
            for x in fase['artigos']:
                if INI <= x['escaner']['pagina'] <= FIM: pontos[ac[x['o'] - 1] + 1] = x['escaner']['pagina']
    xs = sorted(pontos)
    for o in map(int, resto):
        c = ac[o - 1] + 1; a = max(x for x in xs if x <= c); b = min(x for x in xs if x >= c)
        print(o, F[o - 1]['headword'], 'perto da p.', round(pontos[a] + (pontos[b] - pontos[a]) * ((c - a) / (b - a) if b > a else 0)))
else:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    p = int(resto[0]); ids = json.load(open(os.path.join(E, 'pag.json'))); png = os.path.join(E, f'p{p}.png')
    if not os.path.exists(png):
        subprocess.run(['curl', '-sfL', '-m', '90', '-o', png + '.tmp', f'https://drive.usercontent.google.com/download?id={ids[str(p + 20)]}&export=download&confirm=t'], check=True)
        os.replace(png + '.tmp', png)
    im = Image.open(png).convert('L'); w, h = im.size
    im.resize((1100, round(1100 * h / w)), Image.LANCZOS).save(os.path.join(E, f'p{p}-inteira.png'))
    for i, (x0, x1) in enumerate(((0.01, 0.52), (0.48, 0.99))):
        for j in range(3):
            y0, y1 = 0.03 + j * 0.31, 0.03 + j * 0.31 + 0.34
            c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(min(y1, 1) * h)))
            c.resize((1800, round(1800 * c.height / c.width)), Image.LANCZOS).save(os.path.join(E, f'p{p}-{"ED"[i]}{j + 1}.png'))
    print('salvo:', os.path.join(E, f'p{p}-inteira.png'), 'e recortes E1 E2 E3 (coluna esquerda, de cima para baixo) D1 D2 D3 (direita)')
