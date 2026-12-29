# Dossiê final: BDB em português brasileiro

Encerramento da execução iniciada em 24/12/2026 pelo Protocolo Mestre. Data deste documento: 28/12/2026.

## Parecer em poucas linhas

**A edição está concluída na branch editorial, com cinco pontos de leitura em aberto. Ainda não está integrada nem publicada.**

- Os 11.015 artigos da seção hebraica e os 863 da seção aramaica estão traduzidos, revistos e vinculados ao leitor da Bíblia Hebraica.
- Em cinco artigos há um sinal que o escaneamento do livro não deixa ler. O artigo está traduzido; a dúvida está anotada.
- A integração depende do merge do [PR 658](https://github.com/linguasbiblicasoriginais-rgb/scriptura-lexicon/pull/658), decisão do proprietário. O site em produção continua com a versão de 18/12 (até o módulo 089).

Por isso, este dossiê certifica o **escopo editorial, com ressalva**, e **não** certifica a produção.

## 1. Identificação bibliográfica

Brown, Francis; Driver, S. R.; Briggs, Charles A. *A Hebrew and English Lexicon of the Old Testament*. Oxford: Clarendon Press, 1906. Seções: hebraica (BDB-H) e aramaica (BDB-A), mantidas como corpora distintos.

## 2. Identificação da fonte

| | BDB-H | BDB-A |
|---|---|---|
| Fonte digital | [Sefaria, BDB](https://www.sefaria.org/BDB?tab=contents) | [Sefaria, BDB Aramaic](https://www.sefaria.org/BDB_Aramaic?tab=contents) |
| Arquivos | `lexicons/bdbh-batch-001.js` a `111` | `lexicons/bdba-batch-001.js` a `009` |
| Artigos | 11.015 | 863 |
| Links da fonte | 167.528 | 4.857 |

A fonte inglesa não foi alterada: a comparação com o commit `e5af4046` (18/12) não acusa nenhum arquivo modificado. Os defeitos dela ficam registrados fora dela (seções 11 e 13).

Fonte auxiliar: escaneamento do livro impresso cedido pelo proprietário, usado só nos artigos marcados. Nenhuma imagem entrou no repositório.

O documento "(SL) BDB-H - incorporação.md" não existe em nenhuma branch. A norma em vigor é `regras/Rbdbh-pt.txt`.

## 3. Histórico da incorporação

| | Em 24/12/2026 | Em 28/12/2026 |
|---|---|---|
| Hebraico traduzido | 8.165 | 11.015 |
| Hebraico retido | 755 | 0 |
| Hebraico nunca traduzido | 2.095 (8921 a 11015) | 0 |
| Aramaico traduzido | 0 | 863 |

A cronologia completa está nos commits de `e5af4046` até o atual, um por etapa, sem force push.

## 4. Metodologia de tradução

Tradução direta da fonte inglesa, artigo por artigo, segundo `scripts/bdbh-pt/INSTRUCOES-TRADUCAO.md`. O tradutor recebe o artigo inteiro com cada link numerado, e o programa recusa a gravação se faltar, sobrar ou mudar de ordem qualquer link. As escritas hebraica, aramaica, siríaca, árabe, etíope e grega ficam como na fonte. Nenhum outro léxico foi usado para completar lacunas.

O que o tradutor acrescentou para tornar a frase inteligível está entre colchetes (340 artigos).

## 5. Metodologia de revisão

O proprietário decidiu em 24/12: uma passada que reúne revisão e auditoria, contra a fonte, em **todos** os artigos, antigos e novos, por agente diferente do tradutor. Instruções em `scripts/bdbh-pt/INSTRUCOES-REVISAO.md`. Cada artigo tem ficha própria, com resultado, texto anterior e posterior e motivo quando houve mudança (`auditoria/bdbh-pt/L*.json`, `auditoria/bdba-pt/L*.json`).

## 6. Metodologia de auditoria

Auditoria separada, por um terceiro agente, só nos artigos corrigidos, retidos e complexos (fonte com 1.500 caracteres ou mais, ou 40 links ou mais), também por decisão do proprietário. Fichas `A*.json`.

Conferência no livro impresso dos artigos marcados (`I*.json`), com segunda leitura por outro agente do que ela mudou (`K*.json`).

Auditoria global por agente que não participou das etapas anteriores: [BDB-PT-AUDITORIA-GLOBAL.md](BDB-PT-AUDITORIA-GLOBAL.md).

**O que isso não é:** a maioria dos artigos tem uma única leitura contra a fonte além da tradução. São 8.462 no hebraico e 721 no aramaico. Os tradutores, revisores e auditores foram agentes de IA; não houve leitura integral por filólogo humano.

## 7. Metodologia de vinculação bíblica

Toda citação da fonte foi conferida contra o texto do UXLC. Não há deslocamento global de versificação: cada divergência é uma linha em `lexicons/bdbh-pt-destinos.js` ou `bdba-pt-destinos.js`, com a ocorrência exata, o texto da fonte e o destino verificado. O artigo mostra a referência; quando o destino difere do que a fonte digital trazia, a explicação do link avisa.

As remissões do BDB a verbetes do próprio BDB abrem o verbete dentro do Scriptura Lexicon, inclusive entre as seções e entre homônimos.

## 8. Inventário global

Artigo por artigo, com as fichas de cada fase:

- [BDB-H-PT-INVENTARIO.csv](BDB-H-PT-INVENTARIO.csv) (11.015 linhas)
- [BDB-A-PT-INVENTARIO.csv](BDB-A-PT-INVENTARIO.csv) (863 linhas)

Ordinais contínuos, sem falta nem duplicação; 11.015 referências de artigo distintas no hebraico.

## 9. Indicadores

| Dimensão | BDB-H (11.015) | BDB-A (863) |
|---|---|---|
| Traduzidos | 11.015 (100,00%) | 863 (100,00%) |
| Revisão e auditoria combinadas | 11.015 (100,00%) | 863 (100,00%) |
| Auditoria separada | 2.553 (23,18%) | 142 (16,45%) |
| Vistos no livro impresso | 480 (4,36%) | 181 (20,97%) |
| Com segunda leitura do impresso | 334 (3,03%) | 52 (6,03%) |
| Corrigidos em alguma fase | 2.383 (21,63%) | 168 (19,47%) |
| Com ponto ilegível em aberto | 4 (0,04%) | 1 (0,12%) |
| Presentes na branch editorial | 11.015 (100,00%) | 863 (100,00%) |
| Integrados nesta execução | 0 (0,00%) | 0 (0,00%) |
| Publicados em produção nesta execução | 0 (0,00%) | 0 (0,00%) |

"Vistos no livro impresso" conta as fichas dessa fase; em 9 das 480 a leitura não foi conclusiva na primeira vez, e 4 continuam em aberto.

## 10. Relação de módulos

- [BDB-H-PT-INVENTARIO-MODULOS.md](BDB-H-PT-INVENTARIO-MODULOS.md): 111 módulos.
- [BDB-A-PT-INVENTARIO-MODULOS.md](BDB-A-PT-INVENTARIO-MODULOS.md): 9 módulos.

## 11. Revisão retrospectiva

Os 8.165 artigos anteriores foram todos relidos contra a fonte, do primeiro ao último. Somando os novos, a revisão hebraica aprovou 8.998 sem mudança, corrigiu 2.118 e devolveu 139 para nova conferência, todas depois tratadas; um artigo pode ter mais de uma ficha.

Depois da auditoria global foram corrigidos defeitos de forma: abreviaturas gramaticais que tinham ficado como no inglês, resumos cortados no meio da frase, numeração de Neemias 7, intervalos que mostravam só o primeiro versículo, livro ou número repetido, contrações. O registro, com o texto anterior e o posterior dos casos pontuais, está em `auditoria/bdbh-pt/acabamento.json`. O mesmo arquivo lista 42 artigos com retoque mínimo anterior sem ficha própria e 13 em que a sequência de fichas tem um salto.

Essas correções finais de forma foram feitas por regra e verificadas por testes e leitura de exemplos; não passaram por nova auditoria artigo a artigo.

## 12. Regularizações

Os 755 artigos retidos foram traduzidos, revistos e auditados; nenhum permanece retido. A regra que os retinha (link da fonte com destino duvidoso) foi substituída pela tabela de destinos, que resolve a causa.

**Os cinco pontos em aberto**, por falta de nitidez no escaneamento:

| Artigo | Página impressa | O que não se lê |
|---|---|---|
| H832 מֵרוֹז | 72 | uma letra hebraica depois de מֶאֱ |
| H5190 מוֹרָג | 558 | uma vogal árabe |
| H7424 ענב | 772 | volume da revista ZMG, xii ou xli |
| H7634 עָרַךְ | 789 | última cifra de um parágrafo citado, § 22.4.2 ou 3 |
| A338 יַד | 1094 | versículo de Daniel 7; mantido 7.25 |

Nenhum deles altera o significado do verbete. Uma foto nítida dessas páginas basta para resolvê-los.

## 13. Referências bíblicas

| Destino do link | BDB-H | BDB-A |
|---|---|---|
| Versículo no leitor UXLC | 162.128 | 4.459 |
| Verbete do próprio BDB | 5.247 | 406 |
| Apócrifo no leitor da Septuaginta | 20 | 2 |
| Eclesiástico hebraico, sem texto no site: referência com explicação | 96 | 0 |
| Versículo que o UXLC não traz: referência com explicação | 8 | 0 |
| Número que a fonte tomou por citação e não é: texto simples | 220 | 2 |
| **Total** | **167.719** | **4.869** |

O total inclui 191 citações no hebraico e 12 no aramaico que não eram link na fonte digital. O teste automático percorre todos os links: nenhum aponta para versículo ou verbete inexistente. Isso prova que o destino existe; que seja o destino pretendido pelo BDB foi verificado na revisão e na auditoria, não por teste.

## 14. Divergências

Lista completa, com explicação: [BDB-PT-DIVERGENCIAS.csv](BDB-PT-DIVERGENCIAS.csv).

| Tipo | BDB-H (1.748 artigos) | BDB-A (88 artigos) |
|---|---|---|
| Número ou livro errado na fonte digital | 1.022 | 12 |
| Remissão a outro verbete do BDB | 860 | 53 |
| Numeração do BDB diferente da do UXLC | 657 | 4 |
| Destino deduzido do contexto | 519 | 54 |
| Número que não é citação | 220 | 2 |
| Citação partida pela fonte | 186 | 0 |
| Texto e link da fonte em desacordo | 77 | 9 |
| Versículo ausente do UXLC | 8 | 0 |
| **Total** | **3.549** | **134** |

Erros que são do próprio livro impresso foram conservados e anotados na ficha: H3226, 5120, 5499, 7072, 7376, 7402, 9984, 9999; A43, 323, 326, 408, 633, 656, 673, 799.

## 15. Variantes Ketiv e Qere

Lista completa: [BDB-PT-KETIV-QERE.csv](BDB-PT-KETIV-QERE.csv). São 670 artigos hebraicos e 69 aramaicos. Em nenhum artigo a tradução tem menos menções que a fonte. A grafia foi uniformizada para "Ketiv" e "Qere" nos artigos que tinham variantes; as siglas Kt e Qr do original permanecem onde a tradução as conservava.

## 16. Integridade documental

- Fonte inglesa intacta.
- A sequência de links de cada tradução é idêntica à da fonte, nos 11.878 artigos.
- Escritas originais: a auditoria global comparou 148.866 palavras em hebraico, 6.546 em grego, 3.421 em árabe, 2.207 em siríaco e 724 em etíope com a tradução. Todas as diferenças são edições registradas ou variações sem efeito.
- Os 158 artigos aramaicos com siríaco, árabe ou etíope foram todos vistos no livro.

**Limite conhecido.** A fonte digital tem pequenos erros de digitação próprios. No aramaico, cerca de 18% dos 134 artigos vistos no livro sem estarem marcados tinham algum, quase sempre uma letra hebraica ou uma sigla. No hebraico só os artigos marcados foram ao livro, por orientação do proprietário; é provável que erros desse tipo, herdados da fonte, permaneçam nos demais.

## 17. Testes

Executados em 28/12/2026 sobre o texto final:

| Teste | Resultado |
|---|---|
| `node tests/bdbh-pt-destinos.test.cjs` (todos os links das duas seções) | aprovado |
| `node scripts/build-on-demand.mjs` (2.310 módulos, 143.084 registros) | aprovado |
| `node scripts/verify-lsj-index.mjs` | aprovado |
| `tests/bdbh-pt-remissoes-browser.mjs` | 8 de 8 |
| `tests/bdbh-pt-links-browser.mjs` | 3 de 3 |
| `tests/split-reference-browser.mjs` | 4 de 4 |

O build relata uma colisão de identificador, do BDAG ("Euodia"), alheia ao BDB.

**Verificações do GitHub no PR 658:** três estão vermelhas, por causas externas ao BDB. `header-navigation` e `philo-catalog` não conseguem instalar o navegador (versão antiga do Playwright no Ubuntu 26.04). `scripture-reader` espera um só capítulo da NA28 e o repositório já tem os 27 livros; falha igual na branch de integração.

## 18. Homologação funcional

Feita em cópia local do site, no Chromium: abertura do verbete, clique na referência, chegada ao versículo do UXLC, remissão a outro verbete, tela dividida no computador e no celular, teclado. **Não** foi feita no site publicado, porque a versão nova ainda não está lá.

A auditoria global leu por inteiro 40 artigos sorteados (30 hebraicos e 10 aramaicos) e não achou erro de sentido. Com 40 artigos, isso permite afirmar, com 95% de confiança, que menos de cerca de 7% dos artigos teriam erro desse tipo; não permite afirmar que não haja nenhum.

## 19. Evidências Git

| | |
|---|---|
| Repositório | `linguasbiblicasoriginais-rgb/scriptura-lexicon` |
| Branch | `chat-gpt-bdbh-pt` |
| HEAD antes da execução | `e5af4046`, árvore `1521a61b` |
| HEAD com o texto auditado | `7d25286b` |
| HEAD com o acabamento | `b5025a7a`, árvore `062f5ce2` |
| HEAD deste dossiê | o commit que o contém |

Nenhum force push, nenhuma exclusão de histórico, nenhuma escrita em outra branch.

## 20. Evidências de integração

Pendente. O PR 658 (`chat-gpt-bdbh-pt` para `chat-gpt-commits`) está aberto e sem conflito.

## 21. Evidências de publicação

Pendente. A última publicação comprovada é a do módulo 089, em `relatorios/bdbh-pt-2026-12-18-089-certificacao-producao.json`. Nenhum deployment foi pedido nesta execução.

## 22. Parecer final de certificação

| Critério do protocolo (§32) | Situação |
|---|---|
| 1. Artigos inventariados | atendido |
| 2. Artigos processados | atendido |
| 3. Significados traduzidos | atendido |
| 4. Conteúdo editorial traduzido | atendido; permanecem siglas de autores e obras, títulos e latim técnico (q.v., om.) |
| 5. Artigos revisados | atendido |
| 6. Artigos auditados | atendido na forma decidida pelo proprietário: combinada em todos, separada em 2.695 |
| 7. Incorporação histórica reexaminada | atendido |
| 8. Retenções resolvidas ou reconhecidas | atendido; cinco pontos ilegíveis reconhecidos |
| 9. Referências censadas | atendido |
| 10. Referências com destino legítimo vinculadas | atendido para todas as que a fonte marca e para as soltas localizadas por busca |
| 11. Divergências classificadas | atendido |
| 12. Sem links internos incorretos | nenhum conhecido; nenhum sem destino |
| 13. Sem lacunas documentais injustificadas | atendido, com os 42 retoques e 13 saltos declarados na seção 11 |
| 14. Sem duplicações | atendido |
| 15. Sem inglês indevido | nenhum conhecido após busca automática por palavras e abreviaturas |
| 16. Originais íntegros | atendido |
| 17. Testes aprovados | testes do BDB aprovados; três verificações do GitHub falham por causa alheia |
| 18. Presente na branch editorial | atendido |
| 19. Evidências preservadas | atendido |
| 20. Auditoria global independente | concluída |
| Produção: integração autorizada | **pendente** |
| Produção: deployment, funcionamento real, navegação homologada e versão publicada | **pendente** |

**Conclusão:** escopo editorial concluído com a ressalva dos cinco pontos ilegíveis. Certificação em produção não emitida.

---

# Relatório de encerramento da execução

**Identificação.** Fase: encerramento. Módulos: BDB-H 001 a 111, BDB-A 001 a 009. Ordinais: 1 a 11015 e 1 a 863. Branch: `chat-gpt-bdbh-pt`.

**Trabalho realizado.** Examinados 11.878; traduzidos nesta execução 3.713 (755 retidos, 2.095 inéditos e 863 aramaicos); revisados 11.878; auditados separadamente 2.695; admitidos 11.878; retidos 0; regularizados 755.

**Controle bíblico.** Censadas 172.385 referências da fonte, mais 203 acrescentadas; 166.587 abrem versículo no UXLC, 5.653 abrem verbete do BDB, 22 abrem apócrifo; 96 externas sem texto no site; 8 ausentes do UXLC; 222 não eram citações. Divergências classificadas: 3.683. Ketiv e Qere: 739 artigos. Links incorretos conhecidos: 0.

**Validação.** Seção 17.

**Git.** Seção 19. Desde `e5af4046`: módulos hebraicos já existentes modificados, 21 módulos hebraicos e 9 aramaicos novos, tabelas de destinos, fichas, ferramentas, testes e relatórios; arquivos da fonte preservados.

**Progresso global.** Tradução, revisão, auditoria (na forma decidida) e incorporação à branch: 11.878 de 11.878. Integração e publicação: pendentes.

**Impedimentos.** Os cinco pontos ilegíveis, por qualidade da imagem. A integração, por depender de autorização.

**Comando de retomada.**

> Retome o BDB em português no repositório `linguasbiblicasoriginais-rgb/scriptura-lexicon`, branch `chat-gpt-bdbh-pt`. Leia `relatorios/BDB-PT-DOSSIE-FINAL.md`, `regras/Rbdbh-pt.txt` e os checkpoints `lexicons/bdbh-pt-progress.json` e `lexicons/bdba-pt-progress.json`. A tradução, a revisão e a auditoria dos 11.015 artigos hebraicos e 863 aramaicos estão concluídas; não as refaça. Pendências: (1) se o proprietário autorizar, integrar o PR 658 em `chat-gpt-commits`, publicar pelo fluxo normal do projeto, confirmar a versão no ar e testar no site real a abertura de verbetes, os links para o UXLC, as remissões e a tela dividida, registrando a certificação de produção em `relatorios/`; (2) se chegarem imagens melhores das páginas impressas 72, 558, 772, 789 e 1094, resolver H832, H5190, H7424, H7634 e A338 com `scripts/bdbh-pt/impresso.py` e `aplicar.py`. Se o HEAD remoto mudou, reconcilie antes de escrever. Restrições: só essa branch, sem force push, sem alterar a fonte inglesa, sem novo projeto Vercel, sem despesas, sem usar outro léxico para completar o BDB. Para validar: `node scripts/bdbh-pt/extrair.js PASTA`, `node tests/bdbh-pt-destinos.test.cjs`, `node scripts/build-on-demand.mjs` e os três testes de navegador da seção 17. Está concluído quando o merge, o deployment e o teste no site real estiverem comprovados e os cinco pontos estiverem resolvidos ou mantidos como ilegíveis por decisão do proprietário.
