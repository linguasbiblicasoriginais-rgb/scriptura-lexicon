# BDB em português: conferência no livro impresso

Rotina única, só para os artigos marcados com `CONFERIR_NO_IMPRESSO`. O livro serve para tirar a dúvida anotada, não para refazer o artigo.

1. `python3 -I scripts/bdbh-pt/escaner.py PASTA onde ORDINAL` estima a página (erro usual de 0 a 6 páginas; os cabeçalhos das páginas mostram a raiz). `escaner.py PASTA baixar PÁGINA` salva `PASTA/esc/pPÁGINA-inteira.png` e seis recortes: E1–E3 (coluna esquerda, de cima para baixo) e D1–D3 (direita).
2. Localize o artigo pela imagem inteira e leia o ponto no recorte. Para letra pequena, árabe, siríaco ou etíope, amplie a região a partir de `PASTA/esc/pPÁGINA.png` com um script seu e salve só em `PASTA/esc/`.
3. Registre só o que se vê. Letra ou vogal duvidosa: situação `ILEGIVEL`. Nunca complete por dedução, por outro léxico ou pelo que "deveria" estar.
4. Se o impresso resolve, corrija a tradução para o que o livro traz (inclusive a forma em escrita original) em `edicoes` e, para links, em `refs`, segundo `INSTRUCOES-REVISAO.md`. A fonte digital inglesa nunca é alterada: registre o defeito em `fonte`. Se o livro confirma o texto atual, `r` é `A`. Se o próprio livro traz o erro, conserve-o, use `r` `A` e diga isso na leitura.
5. As pp. 1119–1127 trazem *Addenda et Corrigenda*, por página e coluna (5b = p. 5, coluna direita). A fonte digital já os inseriu no meio dos artigos, às vezes fora de ordem: se um trecho não está na página do artigo, procure-o ali.
6. Não procure outros erros na página, mas corrija o que notar no trecho lido.

7. **Artigo truncado ou trecho perdido.** Copie do livro o que falta e traduza-o integralmente em `edicoes`, com as normas de `INSTRUCOES-REVISAO.md`, sem resumir. `de` é o fim atual do PT (ou o ponto da lacuna); `para` repete esse trecho e continua. Cada citação bíblica acrescentada usa `‹+Job 22:26|Jb 22:26›`: antes da barra, o destino no UXLC, com o nome inglês do livro (confira com `verso.py`); depois dela, a citação como está no livro. Remissão a verbete: `‹+BDB, אָב|אב›`, com a ref exata da fonte. Se os números do BDB e do UXLC diferem, o destino é o do UXLC e o rótulo, o do livro. Obra fora da Bíblia Hebraica fica como texto. Proponha também `resumo` com o sentido. Em `fonte`, anote que a fonte digital está truncada. Um artigo assim completado é `C`, não `P`.
8. Só edite onde a forma atual do PT difere do livro. Erro tipográfico da fonte digital em hebraico, árabe ou siríaco, que o livro traz certo, corrige-se no PT.

Cada artigo recebe, além dos campos normais, `"escaner":{"pagina":3,"leitura":"o que o livro traz, em uma frase","situacao":"CONFERIDO"}`. `r`: `A`, `C` ou `P` (`P` se a dúvida continua; nesse caso não use o campo `impresso`). As imagens nunca entram no repositório.

## Segunda leitura (pacotes K)

Outro agente confere na imagem o que a primeira conferência corrigiu (`DE`/`PARA`) ou deixou pendente. Para cada artigo:

1. Leia você mesmo o ponto na página indicada (o texto do pacote é afirmação a testar, não prova) e compare com o `PARA`: letras, sinais, números, completude do trecho reposto, tradução e destino das citações `‹+…|…›`.
2. Se confere, `r` é `A`. Se há erro, corrija em `edicoes` sobre o texto atual (`k/ORDINAL.txt`) e use `C`. Só reverta uma correção se o livro nitidamente a desmente; se a imagem não decide, `A` com a ressalva na leitura.
3. Numa pendência (`P`), tente de novo com outra ampliação. Se resolver, `A` ou `C`; se continuar ilegível, `P` com `situacao` `ILEGIVEL`.
4. O campo `escaner` é obrigatório, com a sua leitura.
