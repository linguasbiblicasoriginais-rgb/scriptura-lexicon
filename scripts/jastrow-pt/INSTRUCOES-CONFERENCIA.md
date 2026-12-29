# Jastrow em português: instruções da revisão (R) e da auditoria (A)

Leia antes `INSTRUCOES-TRADUCAO.md`: as convenções de lá são a norma. Você **não** traduziu estes verbetes e não verá o parecer de quem trabalhou antes. Confronte a tradução com a fonte em **todos** os verbetes do pacote, frase a frase, sem amostragem, sem outros léxicos e sem outros agentes.

## O pacote
`-` é a linha da fonte; `=` é a tradução dela. `S` é a síntese da busca. `!` é um alerta automático a conferir; `?` é uma dúvida ou defeito da fonte já anotado. Verbetes de pura remissão foram traduzidos por tabela, e também precisam de conferência.

## O que conferir
1. **Integralidade**: nenhuma definição, exemplo, parêntese, qualificador ou `{n}` perdido, acrescentado ou longe da sua ideia.
2. **Sentido**: o que o inglês diz, à luz do hebraico/aramaico em `{n}`: sujeito, negação, tempo, regência, homônimos ingleses (por exemplo "cock", "bow", "lot", "pr. n. pl." = nome de lugar), termo técnico de halacá, agricultura, anatomia, medida, moeda.
3. **Gramática**: classe, gênero, número, tronco, estado.
4. **Grau de certeza** e atribuição: hipóteses continuam hipóteses.
5. **Português**: concordância, regência, crase, naturalidade; nenhum inglês sobrando.
6. **Síntese**: verdadeira, curta, com os sentidos principais e sem ambiguidade. "remissão" só serve a verbete de pura remissão: se o verbete define algo ou diz "o mesmo", dê o sentido.
7. **Convenções** de abreviatura e de vocabulário.

Corrija só o que está errado ou é obscuro. Trocar uma boa solução por sinônimo é proibido.

## A saída (texto simples)
```
A A02727 A02728 A02729            aprovados sem mudança (vários por linha; só o que você de fato leu)
C A02730 motivo curto da correção
S nova síntese                     (só se mudar)
? nova nota                        (só se a nota `?` ficou errada; `? -` a apaga)
2 trecho exato atual => trecho corrigido      (2 = segunda linha do verbete; trecho único nela)
2 = linha inteira nova             (quando a linha precisa ser refeita)
P A02731 dúvida que só o livro impresso resolve, e o que olhar nele
```
Um `P` também aceita linhas de correção. Todo verbete do pacote aparece uma vez em A, C ou P. Use `P` só com motivo concreto (forma ilegível ou truncada, citação impossível, trecho que não faz sentido); erro evidente da fonte cuja leitura certa é inequívoca é `C` ou `A`.

O número é o da linha `=` dentro do verbete (1 = a primeira). Este modelo basta: não abra saídas de outros pacotes.

Escreva a saída em partes à medida que lê. No fim rode o comando de validação do cabeçalho até sair `VALIDO`. Responda apenas: nome do pacote, VALIDO ou não, quantos A, C e P.
