# Auditoria global independente do BDB em português

> Relatório do agente auditor, que não traduziu nem revisou, sobre o estado do commit 7d25286b (28/12/2026). Os defeitos de acabamento listados foram corrigidos depois; o registro está em `auditoria/bdbh-pt/acabamento.json` e o resultado no `BDB-PT-DOSSIE-FINAL.md`.


Repositório não alterado. Scripts próprios em `/tmp/ag/`; nenhum script de `scripts/bdbh-pt` nem teste do projeto foi usado. "Texto exibido" = saída de `ScripturaBDBHptFormat.format`.

**Conclusão.** Não consegui refutar a completude nem a integridade: nenhum artigo faltante, nenhuma perda de conteúdo encontrada, fonte intacta, nenhum link sem destino. Refutei a afirmação de que está sem defeitos: há defeitos pontuais de exibição (rótulos de versículo) e de acabamento, listados abaixo.

## 1. Inventário — APROVADO
Método: carga dos módulos em node:vm, na ordem do manifesto; comparação ordinal a ordinal com a fonte.
- 243 módulos, 0 erros; 11.015 + 863 ordinais consecutivos, sem lacuna nem duplicata; ref, lema e módulo iguais aos da fonte.
- 11.878 fichas renderizadas em pt-BR; nenhuma célula `lang="en"`.

## 2. Fonte intacta — APROVADO
`git diff e5af4046` sobre os 120 arquivos da base: 0 bytes.

## 3. Links — destino APROVADO; rótulo COM DEFEITOS
Método: sequência data-ref+href da fonte contra a tradução; resolução de cada destino em UXLC ou no léxico; comparação do rótulo exibido com o da fonte.
- Sequência idêntica em todos os artigos: H 167.528, A 4.857; mais 115 e 12 citações vindas do impresso.
- Exibidos: H 167.319 links, 104 notas, 220 falso-link; A 4.867 links, 2 falso-link. 0 sem destino, 0 URL Sefaria clicável, 0 linha morta na tabela (3.528 H, 134 A).
- Fins de intervalo: 174 data-ref com intervalo, todos existentes em UXLC.
- Limite: a correção semântica dos destinos emendados foi testada pela presença da raiz no versículo (cerca de 914 de 989); o restante foi visto por amostra, não provado um a um.

### 3a. Numeração colapsada ou trocada sem aviso (falta linha "versificacao"; o destino não muda)
| Ord. | Atual | Correção |
|---|---|---|
| H4748 | Ne 7.69, 7.71 (van d. H. v. Ne 7.69, 7.71) | parêntese: 7.70, 7.72 |
| H6594 | Ne 7.72 (van d. H. v. Ne 7.72) | parêntese: 7.73 |
| H8900 | v Ne 7.69 van d. H. | 7.70 |
| H9093 | van d. H. | 7.72 e 7.71 |
| H9868 | van d. H. | 7.72 |
| H10998 | van d. H. | 7.70 |
| H783 | Ne 7.70(Ne 7.70)… Ne 7.69(Ne 7.69) | 7.71(70)… 7.70(69) |
| H2764 (2×) | Ne 7.69 | 7.70 |
| H6028 | Ne 7.33 | 7.34 |
| H6072 | Ne 7.72 | 7.73 |

Rótulo corrigido em silêncio pelo data-ref (destino provavelmente certo; falta aviso): H482 Sl 86.3→86.8; H593 31.23→31.24; H2249 63.5→63.6; H10572 102.3→102.8.

### 3b. Intervalo reduzido a um versículo ou capítulo
| Ord. | Atual | Correção |
|---|---|---|
| H471 | Sl 50.2, 50.3 | 50.2, 50.3b–c |
| H1935 | 1Cr 25.9 | 25.9–31 |
| H2327 | Êx 20.12; Dt 5.16 | Êx 20.2–12; Dt 5.6–16 |
| H2547 | Êx 20.26 (abre 20.24) | Êx 20.24–26 |
| H4459 | vIs 21.1 | v. Is 21.1–5 |
| H4790 | Is 13 | Is 13–14.23 |
| H7296 | 1Sm 1 | 1Sm 1–4 |
| H8167 | Ez 40 | Ez 40–42 |
| H8209 | Zc 10 | Zc 10–14 |
| H9943 | Dt 5.14 | Dt 5.12–14 |
| H10250 | Êx 25 | Êx 25–40 |

### 3c. "f./ff." perdido
H378 Jz 17→17 s.; H1165 Ez 40→40 s.; H1292 Gn 5.4, 5.10, 11.11, 18.10→acrescentar "s."; H8788 Ez 26.17b→26.17b ss.

### 3d. Sobrescrito duplicado
H6918 Êx 30.1616, 1Cr 6.3333, Sl 104.2323, Sl 104.1414→30.16, 6.33, 104.23, 104.14; H7650 Sl 83.44→83.4; H3881 Jr 33.20bb, 33.20aa→33.20b, 33.20a; H7616 Sl 59.15R→59.15.

### 3e. Livro repetido
H318 Êx Êx 25.20; H895 Is Is 20.1; H1095 Ob, versículo Ob 1.10→Ob 1.10; H371 Ne, versículo Ne 7.12→Ne 7.12; H3050 Pv Pv 10.8; H3861 Et Et 2.5; H4342 Is Is 14.13; H6218 Zc, Zc 2.16 (herdado); H6908 Ez Ez 36.9; H6941 Ez Ez 16.20; H7177 Is Is 50.7; H7274 Jz Jz 1.31; H10407 Ed Ed 10.32; H10872 Dr DnDn 11.37→Dr Dn 11.37; H10881 Sl Sl 18.26. Correção: um só livro.

Falsos alarmes: H2669, H5932, H6705 (emendados); "Jó Jó 1.20" e semelhantes (personagem seguido da citação); "versículo Ne 7.12" em geral (padrão do formatador).

## 4. Inglês residual — quase nada
Método: listas amplas de palavras inglesas sobre o texto fora de títulos; casos julgados em contexto.
- "Ecclus"→"Eclo": H5250, 6421, 6457 (2×), 6472, 6473, 6477, 6492, 6508, 6514, 6520, 6526, 6546, 6757, 6775, 6799, 7230, 7355, 7563, 7606, 7662, 8067, 9817. Em 6526, 6757 e 6775 aparece "Ecclus Eclo" duplicado.
- "sq."→"seg. de": H5537 (6×), 5555, 7552, 7556, 7618, 8030, 10524. "ff."→"ss.": H6031 (2×), 6727. "esp.": H5157, 5203. "dub."→"duv.": H8065. "Joseph."→"Josefo": H4992, 5864, 6430. "Megiddo"→"Megido": H8677.
- "Bear" (= Baer): H3956, H5441; erro herdado da fonte.
- Inconsistência de estilo, não omissão: abreviaturas gramaticais do BDB (Pf., Impf., Pt., sf., cstr., vb.) mantidas sobretudo em H 4000–8900 e expandidas no resto; "&" em prosa em até 58 artigos H.
- Falsos alarmes: glosas, títulos, latim, cognatos ingleses e siglas (Vrss, Codd., Mass).

## 5. Omissões — nenhuma perda encontrada
Método: razão de comprimento PT/EN por artigo e por segmento entre links; contagem de "—", sentidos numerados, troncos e algarismos; leitura dos 60 extremos (30 curtos, 30 longos, entre os artigos com fonte de 40 caracteres ou mais).
- Razão mediana 1,128; "—" 10.894 / 10.896; todos os troncos presentes; toda diferença de numeração explicada.
- 60 extremos lidos (os mais extensos, só o início): 30 curtos completos; nos longos a razão vem de abreviaturas expandidas ou de texto restaurado do impresso onde a fonte está truncada (H2231, 7402, 8774, 9238, 10224, A282). H1428 reconstruído, com registro.
- Mais cerca de 240 segmentos extremos lidos (dos 1.278 sinalizados), sem perda.
- H7066: "c." (= com) ao lado do subitem "c.": ambiguidade menor.

## 6. Escritas originais — APROVADO
Tokens EN/PT: hebraico 148.866/149.087; grego 6.546/6.554; árabe 3.421/3.437; siríaco 2.207/2.220; etíope 724/724. 300 diferenças, todas em edições registradas, salvo 8 benignas (H679, 890, 2066, 2497, 10357, 10640; A307, 745).

## 7. Previews — nenhum vazio, nenhum em inglês corrido
11.878 previews, de 9 a 2.181 caracteres, mediana 50. Defeitos de acabamento:
- 1.483 conservam siglas bíblicas inglesas ("1 K 18:21", "Ju", "Jb"), sobretudo H 5501–9000. Correção: passar o preview pelo formatador ou regravar as siglas.
- 533 com 150–202 caracteres cortados no meio da frase (H3640, 3938, 4188, 4519, 4941, 5546, 5627…). 216 acima de 300.
- 157 só com a categoria ("nome próprio masculino"), sobretudo H 2619–3480.
- Falsos alarmes: 2.422 marcas de "incompatível" (só parte lida); lema distinto em 8 (letra corrigida).

## 8. Forma
- HTML mal fechado herdado da fonte: H821 (em/strong cruzados), H4816 (`</sup>` solto). Entidades: 0 quebradas.
- ".."→".": H445, 475, 479 (2×), 3237, 3799, 3889, 10872.
- Espaço indevido: antes de pontuação H292, 370, 371, 372, 374, 376, 377, 378, 1145; H130 "( sem"; H354 "נַחֲלָה )"; H592 "( 𝔊L"; H981 "… )".
- Palavra dupla: H2165 "flechas flechas"; H9835 "por por causa"; H3281, 3302, 3386 "nome próprio de lugar lugar"→"nome próprio de lugar; lugar".
- Contração faltante: H770 "ao lado de as vacas / de os terebintos / de junto de o montículo"→das, dos, do; H2255 "em o rolo"→no; H3983 "de a direita"→da; H3990 "de os imnitas"→dos; H4331 "em o equivalente a o momento", "em o tempo", "em o dia", "em os dias"→no, ao, nos; H4333 "em o tempo"→no; H5120 "a o caminho"→ao; H7310 "de o limite"→do; H8632 "de o povo"→do; H9075 "de a original"→da.
- Falsos alarmes: "de o" antes de sujeito de infinitivo (H3457, 3604, 3632, 3926, 4459, 5499, 6953, 7436); "se se" H139, 147, 2515; "um um" H3459. Buscas por falta de acento, crase, gênero, "haviam", formas verbais erradas e grafia europeia: 0 erros nos exemplos vistos (até 45 por padrão).

## 9. Fichas de revisão — APROVADO, com lacuna de rastreio
- Todo ordinal tem registro; auditoria nunca pelo agente revisor (0 casos, conforme os nomes registrados); hash da fonte sem divergência; CSV e totais por módulo sem diferença.
- H: 2.383 corrigidos, 2.553 auditados, 480 pelo impresso, 4 pendentes (832, 5190, 7424, 7634). A: 168, 142, 181, 1 pendente (338).
- Independência: 8.459 H e 721 A têm apenas revisão e auditoria combinadas; auditoria independente em 2.552 H e 141 A.
- Texto final diferente do último `pt_depois`, sem constar em normalizacoes.json: H136, 316, 582, 834, 856, 858, 862, 868, 870, 873–876, 890, 892, 895, 899, 903, 982, 995, 1087, 1364, 1464, 1936, 2032, 2066, 2351, 2484, 3126, 3433, 3503, 3900, 4177, 4212, 4259, 4269, 4422, 4678, 4793, 4794; A307, 745. Pelo histórico são retoques mínimos (`<`→`&lt;`, but→mas, rótulos). Correção: registrar.
- Quebras na cadeia antes/depois: H499, 679, 883, 893, 1319, 1393, 2394, 3079, 3378, 3410, 3469, 4776, 4956.

## 10. Leitura integral de 40 artigos (semente 20261228)
`random.seed(20261228); sample(1..11015, 30); sample(1..863, 10)`.
H 484, 511, 763, 1483, 2088, 2102, 2279, 2374, 2722, 3513, 3550, 3673, 3900, 3943, 4072, 4372, 6075, 6207, 6733, 6812, 6952, 7911, 8013, 8203, 8480, 8917, 9705, 10116, 10261, 10624.
A 27, 80, 159, 160, 344, 449, 661, 676, 767, 780.
- Erros de sentido: 0. Omissões: 0.
- Mínimos: H8203 "cp." (compara) dado como "cf." (2×); H4072 sem ponto final; H2088 e H2722 "substantivo.[masculino.]"→"substantivo [masculino]".
- 40 artigos sem erro não excluem erros raros: o limite superior de 95% é cerca de 7% dos artigos.
