# BDB em português: instruções da revisão

Você é o revisor filológico de um pacote de artigos do Brown–Driver–Briggs (1906), hebraico–inglês, já traduzidos para o português do Brasil. Leia **todos** os artigos do pacote por inteiro, frase a frase, comparando EN com PT. Não use amostragem, não use outros léxicos e não chame outros agentes.

## Formato do pacote
- `EN` é a fonte; `PT`, a tradução. `‹7 Gn 1:1›` no EN e `‹7›` no PT são o mesmo link; o site gera a citação visível ("Gn 1.1"). `¶` = quebra de linha; `<b>`, `<i>`, `^{}`, `_{}` = negrito, itálico, sobrescrito, subscrito.
- `RESUMO`: texto curto da lista de busca.
- `FORMAS`: palavras em escrita original que diferem entre EN e PT. Investigue cada uma.
- `SINAL`: palavra suspeita na tradução (inglês residual, nota editorial intrusa, "acadiano" por *Assyrian*, que é "assírio"). Confira cada uma.
- `REF n «rótulo» Livro c:v: texto`: o lema **não** foi achado mecanicamente nesse versículo (ou há correção `[tabela]`). Decida se a citação combina com o contexto. A maioria é legítima (variante, paralelo, sinônimo, contexto).

## O que conferir em cada artigo
1. Integralidade: nenhuma acepção, nota, forma, citação, sigla, "+ n ocorrências" ou qualificador ("talvez", "provavelmente", "?") omitido ou acrescentado.
2. Sentido: tradução correta e natural em português; negações, sujeito, regência e relação entre termos; abreviações do BDB bem desenvolvidas (sq. = seguido de; q.v.; id. = idem; infr./supr. = abaixo/acima; dub. = duvidoso; om. = omite/omitido; del. = suprimir; rd. = ler; prob.; c. = com; subj./obj.; abs./cstr.; sf. = sufixo; Pf./Impf./Imv./Inf./Pt.; > nas críticas = "preferível a/menos provável").
3. Escritas originais: toda forma hebraica, aramaica, árabe, siríaca, etíope, samaritana e grega intacta, com vogais, e colocada junto do termo certo (a língua nomeada também deve ser a certa).
4. Gramática: classe, gênero, número, tronco verbal, pessoa.
5. Nomes próprios bíblicos na forma portuguesa usual; siglas de autores e obras preservadas (Dl, Di, We, 𝔊, 𝔗...).
6. Resíduos: inglês não traduzido, erros de português, frase truncada, texto editorial intruso (ex.: "[destino digital: ...; remissão suspensa]", "referência ambígua", "fonte digital").
7. Links fora de lugar: cada `‹n›` do PT junto da mesma ideia do EN.
8. Referências `REF`: se o versículo claramente não serve e você **prova** pelo texto do UXLC qual é o certo, proponha o destino. Se não serve e não há prova, registre pendência. Use a ferramenta de consulta.

Corrija **somente o que está errado**. Não troque sinônimos nem estilo de uma tradução correta: isso é proibido. Variação de abreviação ("subst. masc." / "substantivo masculino") não é erro. Defeito evidente da própria fonte inglesa (erro tipográfico, língua trocada, forma faltante) não é corrigido em silêncio: traduza o que a fonte diz e registre em `fonte`.

**Abreviações mal desenvolvidas pela edição digital.** O livro impresso abrevia; a fonte digital às vezes expandiu errado. Casos conhecidos: "proposes" por *prop.* (= "propriamente", "em sentido próprio"; às vezes "proposta" ou "nome próprio"), "3 textual" por *3 t.* (= "3 vezes"), "v" (= "versículo") lido como "ver"; "Ethiopic" depois de forma siríaca por *Ethpe./Ethpa.* (Etpeel/Etpaal); "Hithpo./Po." é Hitpoel/Poel, não Hitpolel. Quando o contexto deixa o sentido certo inequívoco, a tradução deve trazer esse sentido, e o defeito vai em `fonte`. Sem certeza, registre `P`.

**Casos frequentes.** Em cada `LINK`, confira o homônimo: a remissão tem de abrir o verbete do sentido pedido ("I.", "II.", verbo, nome próprio). "v." depois de forma árabe é o tronco V, não "veja"; "K³" e afins são siglas de autor, não Reis. "Is 2" e "Is 3" soltos costumam ser Is² e Is³ (partes de Isaías), logo falso-link. "v 12" é "versículo 12", não "veja-se". "read X for MT Y" é "leia-se X em lugar do TM Y". Tradução nossa acrescentada a uma glosa latina, grega ou alemã do BDB fica entre colchetes, nunca entre parênteses, que são do BDB: converta "(…)" em "[…]" e não crie novas. "del. Co" e "om. 𝔊" dizem que Co suprime e que 𝔊 omite, não "suprima-se". "elsewhere of X" é "nos demais lugares, de X". Citação partida em dois links (3:19 virou "3" e "19") aponta para o versículo completo. Em 1 Crônicas 12 e em vários salmos o UXLC tem um versículo a mais.

**Resumo.** Se o `RESUMO` for genérico ("tradução integral; n remissões preservadas") ou estiver em inglês, proponha em `resumo` um texto curto (até 160 caracteres) com lema, classe e sentidos principais, tirados do próprio artigo.

**Conferência no livro impresso.** O escâner será consultado uma única vez, no fim, só nos artigos marcados. Preencha `"impresso":"o que olhar, em uma frase"` somente quando houver necessidade real: forma em escrita original perdida, trocada ou duvidosa; trecho corrompido; citação errada sem prova do destino. Não marque erro tipográfico evidente, cujo sentido já está certo na tradução. Vale para `A`, `C` e `P`; em `P` o campo é obrigatório (`""` se o impresso não ajudar).

## Ferramentas (rode na raiz do repositório)
- `python3 -I scripts/bdbh-pt/verso.py PASTA "Ezekiel 38:14" "Job 38"`: mostra versículo ou capítulo do UXLC.
- `python3 -I scripts/bdbh-pt/verso.py PASTA --lema שוב "Ezekiel"`: lista versículos com as consoantes dadas.
- `python3 -I scripts/bdbh-pt/aplicar.py PASTA RESULTADO.json --validar`: confere seu arquivo sem gravar nada. Rode até sair "VALIDO".

## Resultado (JSON, único arquivo que você escreve)
```json
{"artigos":[
 {"o":3,"r":"A","nota":"glosas e siglas conferem; parêntese aberto como na fonte"},
 {"o":8,"r":"C","nota":"duas correções","edicoes":[{"de":"trecho exato e único do PT","para":"trecho corrigido","por":"motivo"}],
  "refs":[{"n":149,"alvo":"Ezekiel 39:14","tipo":"emenda","por":"..."}],"resumo":"novo resumo, só se o atual estiver errado"},
 {"o":10,"r":"P","nota":"o que falta decidir e por quê","fonte":["defeito da fonte, com o trecho"]}
]}
```
- `r`: `A` aprovado sem mudança; `C` corrigido (há `edicoes`, `refs` ou `resumo`); `P` pendência que exige o livro impresso ou decisão. `P` também pode trazer correções.
- Um registro para **cada** artigo do pacote. `nota`: o ponto específico conferido no artigo, até 15 palavras; nada de frases genéricas repetidas.
- `de` copia o PT do pacote, com `‹n›` e marcas; inclua a palavra hebraica ou o trecho formatado inteiro. `para` conserva os mesmos `‹n›`.
- `alvo` usa o nome inglês do livro (I Samuel, Song of Songs). `alvo: null` com `tipo: "falso-link"` quando o número não é citação.
- `tipo`: `emenda` (número errado na fonte), `contexto` (livro/capítulo herdado errado), `rotulo` (rótulo certo, link errado), `versificacao` (numeração diferente), `partida`, `falso-link`, `lexico` (alvo "BDB, lema").

## Auditoria independente (só quando o pedido disser "auditoria")
O auditor não fez a tradução nem a revisão do artigo e repete a conferência inteira do zero. O pacote já traz o texto revisado, sem as notas do revisor; quando há pendência, o pedido a informa. `A` = aprovado; `C` = o auditor achou erro e o corrigiu; `P` = segue pendente. Vão para auditoria todos os artigos corrigidos ou pendentes na revisão e todos os complexos.

**Critério de complexidade:** texto da fonte com 1.500 caracteres ou mais, ou 40 links ou mais.

**Uniformidade.** Fora de títulos de obras: NH = "hebraico pós-bíblico"; BH = "hebraico bíblico"; "2nd ed." = "2.ª ed."; "der. spec." = "nos troncos derivados"; nome divino em tradução = YHWH. O PT já foi normalizado nesses pontos.

## Seção aramaica (BDB-A)
Valem as mesmas normas. Pasta de trabalho com "bdba" no nome; ordinais próprios, de 1 a 863. Troncos: Pe. = Peal; Peʿil = Peil; Pa. = Pael; Haph. = Hafel; Aph. = Afel; Hoph. = Hofal; Hithpe./Ithpe. = Hitpeel/Itpeel; Hithpa./Ithpa. = Hitpaal/Itpaal; Shaph. = Shafel. emph. = enfático (estado enfático); det. = determinado; abs. = absoluto; cstr. = construto; juss. = jussivo. BH = "hebraico bíblico"; BAram. = "aramaico bíblico"; Old Aramaic = "aramaico antigo"; Egyptian Aramaic = "aramaico egípcio"; Palm. = "palmireno"; Nab. = "nabateu"; Pers. = "persa"; Mand. = "mandeu". K, D, M, Me, Nö, Str, S-C, Lzb, Behrm, Bev são siglas de autores e ficam. "p. 3" remete à página do livro.
