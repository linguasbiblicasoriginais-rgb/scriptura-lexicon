"""Jastrow pt-BR: leitura da fonte, forma compacta com marcadores e validação da tradução.
A fonte (lexicons/jastrow-source-lote-NNNN.json) nunca é alterada. Cada acepção vira uma linha; hebraico, aramaico,
grego e citações viram marcadores {n}, que a tradução só reposiciona: o programa os repõe a partir da fonte."""
import hashlib, re, os, json, glob, unicodedata, xml.etree.ElementTree as ET
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PT_DIR = os.path.join(RAIZ, 'lexicons', 'jastrow-pt')
FICHAS = os.path.join(RAIZ, 'auditoria', 'jastrow-pt')
BLOCO = {'plural-form', 'notes', 'definition', 'binyan-name', 'binyan-form', 'language-key', 'language-reference', 'senses', 'alternative', 'number', 'pos'}

def fonte():
    """Lista de registros da fonte, na ordem do livro: ordinal, id, xml."""
    out = []
    for f in sorted(glob.glob(os.path.join(RAIZ, 'lexicons', 'jastrow-source-lote-*.json'))):
        for r in next(v for v in json.load(open(f, encoding='utf-8')).values() if isinstance(v, list)):
            out.append({'o': r['ordinal'], 'id': re.search(r'id="([^"]+)"', r['source_xml']).group(1), 'xml': r['source_xml'], 'sha': hashlib.sha256(r['source_xml'].encode()).hexdigest(), 'lote': f[-9:-5]})
    f = os.path.join(RAIZ, 'lexicons', 'jastrow-addenda-fonte.json')
    if os.path.exists(f):
        for r in json.load(open(f, encoding='utf-8'))['records']:
            out.append({'o': r['ordinal'], 'id': re.search(r'id="([^"]+)"', r['source_xml']).group(1), 'xml': r['source_xml'], 'sha': hashlib.sha256(r['source_xml'].encode()).hexdigest(), 'lote': 'adenda'})
    return out

def _limpar(xml):
    return ET.fromstring(re.sub(r'\n', '', xml))

class Linha:
    """Acumula texto e, em paralelo, o rid de remissão de cada caractere."""
    def __init__(s): s.t = []; s.r = []
    def por(s, txt, rid=None):
        s.t.append(txt); s.r.extend([rid] * len(txt))
    def texto(s): return ''.join(s.t)

def _andar(e, L, rid, paginas, pular=()):
    def add(t):
        if t: L.por(t, rid)
    if e.tag == 'pgbrk':
        paginas.append(e.get('id')); return
    if e.tag == 'xref': rid = e.get('rid')
    if e.tag in BLOCO and L.t and not re.search(r'[\s(\[—]$', L.texto()): L.por(' ')
    ab, fe = {'italic': ('_', '_'), 'sup': ('^', ''), 'sub': ('~', ''), 'bold': ('_', '_')}.get(e.tag, ('', ''))
    vazio = not ''.join(e.itertext()).strip()
    if vazio and e.tag in ('sup', 'sub', 'italic', 'bold'): add(''.join(e.itertext())); return
    # espaços nas bordas do itálico ficam fora dele
    if fe:
        t = ''.join(e.itertext()); esq = t[:len(t) - len(t.lstrip())]; dire = t[len(t.rstrip()):]
        add(esq); add('_')
        M = Linha(); _filhos(e, M, rid, paginas)
        mt = M.texto(); i = len(mt) - len(mt.lstrip()); j = len(mt.rstrip())
        
        if not re.search(r'\w', mt): L.por(mt[i:j]) if L.t.pop() == '_' and not L.r.pop() else L.por(mt[i:j]); add(dire); return
        L.t.append(mt[i:j]); L.r.extend(M.r[i:j]); add('_'); add(dire); return
    add(ab); _filhos(e, L, rid, paginas)

def _filhos(e, L, rid, paginas):
    if e.text: L.por(e.text, rid)
    for c in e:
        if c.tag != 'IGNORAR': _andar(c, L, rid, paginas)
        if c.tail: L.por(c.tail, rid)
        if c.tag in ('plural-form',) and c.tail and not re.match(r'[\s,.;:)\]—’\'"]', c.tail):
            pass

def ler(xml):
    """dict: lemas, hw (número do homônimo), classe, linhas [{num, texto, rids, tronco}], paginas"""
    e = _limpar(xml); pg = []; T = lambda x: re.sub(r'\s+', ' ', ''.join(x.itertext())).strip()
    r = {'id': e.get('id'), 'lemas': [], 'hw': '', 'classe': '', 'linhas': [], 'paginas': pg}
    pre = Linha()
    def senses(no, pre, tronco):
        k = 0
        for s in no.findall('sense'):
            L = pre if k == 0 else Linha(); num = ''
            for c in s:
                if c.tag == 'number' : num = (num + ' ' + T(c)).strip()
                else: _andar(c, L, None, pg)
                if c.tail and c.tail.strip(): L.por(c.tail)
            # número de acepção também pode vir dentro da definição; fica no texto
            r['linhas'].append(_fechar(L, num, tronco if k == 0 else '')); k += 1
        if k == 0 and pre.texto().strip(): r['linhas'].append(_fechar(pre, '', tronco))
        return k
    usado = False
    for c in e:
        if c.tag == 'head-word': r['lemas'].append(T(c))
        elif c.tag == 'hw-number': r['hw'] = (r['hw'] + ' ' + T(c)).strip()
        elif c.tag == 'pos' and not usado: r['classe'] = (r['classe'] + ' ' + T(c)).strip()
        elif c.tag == 'senses': senses(c, pre if not usado else Linha(), ''); usado = True
        elif c.tag == 'binyan':
            if not usado and pre.texto().strip(): r['linhas'].append(_fechar(pre, '', '')); 
            usado = True; P = Linha()
            for d in c:
                if d.tag == 'senses': senses(d, P, 'b'); P = Linha()
                else: _andar(d, P, None, pg)
            if P.texto().strip(): r['linhas'].append(_fechar(P, '', 'b'))
        else: _andar(c, pre if not usado else Linha(), None, pg)
        if c.tail and c.tail.strip(): pre.por(c.tail)
    if not usado and pre.texto().strip(): r['linhas'].append(_fechar(pre, '', ''))
    r['linhas'] = [l for l in r['linhas'] if l['texto'] or l['num']]
    return r

def _fechar(L, num, tronco):
    t = L.texto(); rr = L.r; out = []; r2 = []
    for ch, x in zip(t, rr):
        if ch.isspace():
            if out and out[-1] != ' ': out.append(' '); r2.append(x)
        else: out.append(ch); r2.append(x)
    while out and out[-1] == ' ': out.pop(); r2.pop()
    # espaço que a fonte digital omite entre escrita latina e hebraica
    o2, r3 = [], []
    for k, ch in enumerate(out):
        a = out[k-1] if k else ' '
        if (re.match(rf'[{HB}]', ch) and re.match(r'[A-Za-z.,;:]', a) and ch != '\u0307') or (re.match(rf'[{HB}]', ch) and k > 1 and out[k-2] == '^') or (re.match(r'[A-Za-z]', ch) and re.match(rf'[{HB}]', a) and a != '\u0307'):
            o2.append(' '); r3.append(None)
        o2.append(ch); r3.append(r2[k])
    s = ''.join(o2); r2 = r3
    return {'num': num, 'texto': s, 'rids': r2, 'tronco': tronco}

# ---------- marcadores ----------
HB = r'\u0590-\u05ff\ufb1d-\ufb4f\u0307'
HEB = rf"[…√]? ?[{HB}](?:[{HB}'\"’‘״׳\u200c\u200e\u200f…\-\u0323]|[ ,;.]+(?=[{HB}…])|[ ]?…[ ]?(?=[{HB}]))*(?: ?…(?![A-Za-z]))?"
GR = r'[\u0370-\u03ff\u1f00-\u1fff](?:[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f’᾽\'\-]|[ ,]+(?=[\u0370-\u03ff\u1f00-\u1fff]))*'
AR = r'[\u0600-\u06ff\u0700-\u074f](?:[\u0600-\u06ff\u0700-\u074f\u0300-\u036f]| (?=[\u0600-\u06ff\u0700-\u074f]))*'
ROM = r'(?:[IVXLC]+)'
BIB = ['Gen.','Ex.','Exod.','Lev.','Num.','Deut.','Josh.','Jud.','Judg.','I Sam.','II Sam.','Sam.','I Kings','II Kings','I Kgs.','II Kgs.','Kings','Is.','Jer.','Ez.','Ezek.','Hos.','Joel','Am.','Ob.','Obad.','Jon.','Jonah','Mic.','Nah.','Nahum','Hab.','Zeph.','Hag.','Zech.','Mal.','Ps.','Prov.','Job.','Job','Cant.','Ruth','Lam.','Koh.','Esth.','Dan.','Ezra','Neh.','I Chr.','II Chr.','Chr.','I Chron.','II Chron.']
TRAT = ['Ber.','Peah','Dem.','Kil.','Shebi.','Ter.','Maasr.','Maas. Sh.','Ḥall.','Hall.','Orl.','Bicc.','Sabb.','Erub.','Pes.','Shek.','Yoma','Succ.','Bets.','R. Hash.','Taan.','Meg.','M. Kat.','Ḥag.','Hag.','Yeb.','Keth.','Ned.','Naz.','Sot.','Gitt.','Git.','Kidd.','Kid.','B. Kam.','B. Mets.','B. Bath.','Snh.','Macc.','Shebu.','Eduy.','Ed.','Ab. Zar.','Ab. d’R. N.','Ab.','Hor.','Zeb.','Men.','Ḥull.','Hull.','Bekh.','Arakh.','Tem.','Ker.','Kerith.','Meil.','Tam.','Midd.','Kin.','Kel. B. Kam.','Kel. B. Mets.','Kel. B. Bath.','Kel.','Ohol.','Neg.','Par.','Toh.','Mikv.','Nidd.','Makhsh.','Zab.','T’bul Yom','Yad.','Ukts.','Der. Er.','Der. Er. Zuṭa','Treat. Sof’rim','Sof’rim','S’maḥ.','Treat. S’maḥoth']
_or = lambda l: '|'.join(re.escape(x).replace(r'\ ', ' ?') for x in sorted(l, key=len, reverse=True))
LOC = (rf"(?:(?:s\. |ch\. |p\. |pp\. |note |§ ?|fol\. |Par\. |Perek |vs?\. ?)?(?:{ROM}(?![A-Za-z’])(?: ?\({ROM}\))?|\({ROM}\)|\d+)"
       rf"(?:\^(?:\d+|[a-d]{1,2}(?![a-z])|[a-d]))*(?:[a-d](?![A-Za-z’.]))?|beg\.|end\b|top\b|bot\.|sq\.|sqq\.)")
LOCS = rf"{LOC}(?:(?:, |—|–|-| |; | ?\^|)(?:a\. )?{LOC})*(?: ?\^[a-d]\d*)?"
OBRA = r"(?:Mekh\.|Sifra|Sifré|Tanḥ\.|Pesik\. R\.|Pesik\.|Yalk\.|Midr\.)(?: (?:ed\. Bub\.|[A-ZḤḲṬ][\w’ʿ.]*|hak-\w+),?){1,4}"
PREF = r"(?:Y\. |Tosef\. |Bab\. |Mish\. |Targ\. (?:O\. |Y\. |Y\. ?II |Y\. ?I |II |I )?|Yalk\. |Pesik\. |Tanḥ\. |Midr\. )?"
SOLTAS = r"Mekh\.|Sifra|Sifré(?: Num\.| Deut\.)?|Pesik\. R\.|Midr\. Till\. to Ps\.|Midr\. Sam\.|Midr\. Prov\. to|Tosef\.|\b[Ii]b\."
REF = (rf"(?:{OBRA} (?:ed\. Bub\. )?{LOCS}"
       rf"|(?:{PREF}(?:{_or(TRAT)}|{_or(BIB)})(?: R\.)?(?: to)?|{SOLTAS}) (?:ed\. )?{LOCS}"
       r"|\bpp?\. \d+(?:\^(?:\d+|[a-d]{1,2}(?![a-z])|[a-d]))*(?:, note \d+)?|\bnote \d+)")
IBS = r"\b[Ii]b\.(?:\^[a-d]\d*)?|\ba\. v\. fr\.|\ba\. fr\.|\ba\. e\.|\bl\. c\.|\ba\. l\."
PROT = re.compile('|'.join(f'(?:{x})' for x in (HEB, GR, AR, REF, IBS)))
SEP = re.compile(r'[\s,;.—]*$')

def marcar(linha):
    """Devolve (texto com {n …} para leitura, lista de marcadores [(texto, [(ini, fim, rid)])], esqueleto com {n})."""
    t = linha['texto']; segs = []
    for m in PROT.finditer(t):
        a, b = m.span()
        while a < b and t[a] == ' ': a += 1
        while a < b and t[b-1] == ' ': b -= 1
        if a == b: continue
        if segs and SEP.match(t[segs[-1][1]:a]): segs[-1][1] = b
        else: segs.append([a, b])
    marc, esq, vis, p = [], [], [], 0
    for n, (a, b) in enumerate(segs, 1):
        spans, i = [], a
        while i < b:
            r = linha['rids'][i]; j = i
            while j < b and linha['rids'][j] == r: j += 1
            if r: spans.append((i - a, j - a, r))
            i = j
        marc.append({'t': t[a:b], 'x': spans})
        esq += [t[p:a], '{%d}' % n]; vis += [t[p:a], '{%d %s}' % (n, t[a:b])]; p = b
    esq.append(t[p:]); vis.append(t[p:])
    return ''.join(vis), marc, ''.join(esq)

def verbete(rec):
    v = ler(rec['xml']); v['o'] = rec['o']
    for l in v['linhas']: l['vis'], l['marc'], l['esq'] = marcar(l)
    return v
