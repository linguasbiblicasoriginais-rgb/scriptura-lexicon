"""Tradução determinística das linhas feitas só de remissões e fórmulas fixas do Jastrow.
Uma linha só é traduzida aqui se TODO o seu texto, fora dos marcadores, for composto de fórmulas da tabela."""
import re
T = [
 (r'v\. sub\.? ', 'v. sob '), (r'v\. next wds\.', 'v. os verbetes seguintes.'), (r'v\. next w\.', 'v. o verbete seguinte.'), (r'v\. next art\.', 'v. o artigo seguinte.'),
 (r'v\. preced\. wds\.', 'v. os verbetes precedentes.'), (r'v\. preced\. w\.', 'v. o verbete precedente.'), (r'v\. preced\. art\.', 'v. o artigo precedente.'), (r'v\. preced\.', 'v. o precedente.'),
 (r'v\. foreg\.', 'v. o precedente.'), (r'v\. ', 'v. '), (r'q\. v\.', 'q. v.'), (r'cmp\. ', 'cp. '),
 (r'some ed\.', 'algumas ed.'), (r'ed\. Zuck\.', 'ed. Zuck.'), (r'ed\. Lag\.', 'ed. Lag.'), (r'ed\. Bub\.', 'ed. Bub.'), (r'ed\. Berl\.', 'ed. Berl.'), (r'ed\. Fr\.', 'ed. Fr.'), (r'Ms\. M\.', 'Ms. M.'), (r'Ms\. ', 'Ms. '), (r'Ar\.', 'Ar.'), (r'Var\.', 'Var.'),
 (r'read: ?$', 'ler:'), (r'read: ', 'ler: '), (r'read ', 'ler '), (r'\bor\b', 'ou'), (r'\ba\. ', 'e '), (r'\band\b', 'e'),
 (r'pl\. of ', 'pl. de '), (r'Pl\. of ', 'Pl. de '), (r'constr\. of ', 'constr. de '), (r'const\. of ', 'constr. de '), (r'fem\. of ', 'fem. de '), (r'f\. of ', 'f. de '), (r'part\. of ', 'part. de '), (r'Part\. of ', 'Part. de '), (r'inf\. of ', 'inf. de '), (r'imper\. of ', 'imper. de '), (r'imperat\. of ', 'imper. de '), (r'denom\. of ', 'denom. de '),
 (r'_?Af\._? of ', 'Af. de '), (r'_?Pi\._? of ', 'Pi. de '), (r'_?Pa\._? of ', 'Pa. de '), (r'_?Hif\._? of ', 'Hif. de '), (r'_?Nif\._? of ', 'Nif. de '), (r'_?Ithpa\._? of ', 'Itpa. de '), (r'_?Ithpe\._? of ', 'Itpe. de '), (r'_?Hithpa\._? of ', 'Hitpa. de '),
 (r'constr\. ', 'constr. '), (r'const\. ', 'constr. '), (r'Pl\. ', 'Pl. '), (r'pl\. ', 'pl. '),
 (r'pr\. n\. pl\.', 'n. pr. de lugar'), (r'pr\. n\. m\.', 'n. pr. m.'), (r'pr\. n\. f\.', 'n. pr. f.'), (r'm\. pl\.', 'm. pl.'), (r'f\. pl\.', 'f. pl.'), (r'\bm\.', 'm.'), (r'\bf\.', 'f.'),
 (r'ch\. same\.', 'cald., o mesmo.'), (r'ch\. same', 'cald., o mesmo'), (r'\bch\.', 'cald.'), (r'\bh\.', 'hebr.'), (r'b\. h\.', 'h. b.'), (r'same\.', 'o mesmo.'), (r'\bend\b', 'fim'),
 (r'\b(?:III|II|IV|VI|V|I)\b', None), (r'\{\d+\}', None), (r'\d+\)', None), (r'[\s,;.:=()\[\]—]', None)]
T = [(re.compile(a), b) for a, b in T]
def auto(esq):
    """Tradução ou None se sobrar qualquer palavra fora da tabela."""
    i, out = 0, []
    while i < len(esq):
        for rx, b in T:
            m = rx.match(esq, i)
            if m and m.end() > i: out.append(m.group(0) if b is None else b); i = m.end(); break
        else: return None
    return ''.join(out)
CLASSE = {'m.': 'm.', 'f.': 'f.', 'pr. n. m.': 'n. pr. m.', 'm. pl.': 'm. pl.', 'pr. n. pl.': 'n. pr. de lugar', 'pr. n.': 'n. pr.', 'f. pl.': 'f. pl.', 'pr. n. f.': 'n. pr. f.', 'pron.': 'pron.', '': ''}
