# BDAG — Plano mestre de conclusão

Versão 1.0.0 · 30/11/2026 · Scriptura Lexicon / GDHAGP

## 1. Autoridade, escopo e base congelada

Plano operacional complementar a `regras/Rbdag.txt` e `regras/Rauditoria.txt`, que prevalecem. Não altera corpus, IDs, denominadores, fonte, permissões, automações, integração nem certificações anteriores. Branch exclusiva `chat-gpt-bdag`; base `ae3c588b7e62fac20bf4d2dbec3b4bc010882019`, árvore `91fffc5089757be01880fab5bd19479c170ddb18`. Inventário 031 `4506b69ba92476c8211f5ac9e9f0b6cb15d99374`; Rbdag de base `7e69bc93ebeac29e31563f1adbc3666f303a673d`; Rauditoria `17c21241ccdcd51a6450d7db5bd8ed799b0f3e67`. O manifesto `docs/BDAG_ESTADO_DE_CONCLUSAO.json` é o estado estruturado; o plano fixa critérios e dependências. Consultar ambos no HEAD remoto antes de cada ciclo. Preservar inventários 001–031 e revalidações 010, 018 e 022.

Fonte exclusiva para confronto direto e tradução: A Greek-English Lexicon of the New Testament and Other Early Christian Literature - Frederick William Danker, Walter Bauer.html (identificador histórico file_00000000429c820eb5aa2bcab96f1572). Não substituir por PDF, outro léxico, outra edição ou memória; não contornar o bloqueio 025. Preservar separação Fonte / Tradução / Análise / GDHAGP. Evidência indireta não é nova consulta direta, e título Tradução integral não certifica o conteúdo.

## 2. Situação de partida e indicadores

| Indicador | Numerador | Denominador | % | Método |

|---|---:|---:|---:|---|

| historicalIncorporation — artigos históricos / ocorrências c71 | 8109 | 8287 | 97,85 | razão provisória, unidades diferentes |

| inventoryCoverageProxy — cabeçalhos / linhas c71 | 7330 | 8110 | 90,38 | proxy documental, não censo definitivo |

| historicalReconciliation — linhas reconciliadas / linhas c71 | 6225 | 8110 | 76,76 | série histórica congelada |

| includingIndirectReconciliation — linhas reconciliadas / linhas c71 | 7330 | 8110 | 90,38 | inclui evidência indireta |

| historicalPairs — pares / artigos históricos | 6224 | 8109 | 76,75 | proxy de cobertura |

| includingIndirectPairs — pares / artigos históricos | 7329 | 8109 | 90,38 | proxy de cobertura |

| exactCorrespondences — pares exatos / pares confrontados | 7285 | 7329 | 99,40 | inclui indiretos |

| availableIndirectCoverage — ordinais cobertos / inventário herdado | 7330 | 7330 | 100,00 | esgotamento, não completude do léxico |

| historicalModules — módulos completos | 300 | 395 | 75,95 | série histórica |

| includingIndirectModules — módulos completos | 355 | 395 | 89,87 | inclui indiretos, exclui 0356 parcial |

| doubleLines — linhas duplas | 170 | 177 | 96,05 | inclui indiretos |

| directRetrospective — cabeçalhos | 0 | 1105 | 0,00 | nova série F02; não implica inexistência de evidência direta anterior |

| definitiveIncorporation — artigos incorporados / artigos censitados | N/D | N/D | N/D | a determinar em F05 |

| atomicAudit — AUDITORIA_CONCLUIDA / artigos censitados | N/D | N/D | N/D | não certificado; não presumir zero histórico |

Histórica até 025, congelada: 6224 pares, 6225 linhas, 6186 exatas, 6220 IDs, 37 diferenças, 163 linhas duplas, 87 remissões agrupadas mais uma reclassificação complementar, 300 módulos. Incluindo indireta até 031, congelada como fotografia histórica: 7329 pares, 7330 linhas, 7285 exatas, 7325 IDs, quatro colisões, 43 diferenças (seis provisórias), 170 linhas duplas, 355 módulos completos e 0356 parcial (cinco pares), oito candidatos agrupados indiretos. Ordinal 439 compartilhado com 438; não inventar lacuna nem forçar bijeção. 8109 artigos históricos, 8287 ocorrências c71/denominador provisório, 8110 linhas c71, 177 duplas, 25 seções c69, 7330 cabeçalhos inventariados.

8287 − 8110 = 177; 8110 − 8109 = 1; 8287 − 8109 = 178. A aritmética não prova equivalência lexicográfica nem 178 artigos faltantes. Diferença nominal 8110 − 7330 = 780 não é meta definitiva de artigos. Nenhuma porcentagem média das oito fases; unidades, séries e denominadores independentes. N/D não significa zero.

## 3. Fases, dependências e critérios de aceitação


### F01 — Restabelecimento documental

Estado inicial: **BLOQUEADA**. Dependências: nenhuma; condição externa de acesso. Unidade: condições de aceitação. Meta: 5; certificado nesta fase: 0.

- Via de acesso canônico explicitamente autorizada e efetivamente disponível, sem contorno do bloqueio 025

- Identidade e versão da fonte verificadas contra proveniência histórica; registrar SHA-256 quando bytes autorizados estiverem disponíveis, caso contrário identificação verificável e limitação

- Validar estabilidade de c71/c72/c69 e checkpoint de paginação 7500 sem alterar estado anterior até aprovação

- Reconsultar os cinco ordinais 5998, 6053, 6110, 6137 e 6142, registrando contexto remissivo e ocorrências efetivamente verificadas; manter bloqueios se não resolvidos

- Publicar evidência de liberação e checkpoint de retomada; nenhuma certificação por mera autorização verbal

Próximo passo: Aguardar disponibilização/autorização efetiva; nenhuma tentativa de acesso ou materialização enquanto o bloqueio persistir.


### F02 — Reconciliação direta retrospectiva

Estado inicial: **AGUARDANDO_F01**. Dependências: F01. Unidade: cabeçalhos reconfrontados diretamente nesta nova série. Meta: 1105; certificado nesta fase: 0.

- Confrontar cada ordinal 6226–7330 com fonte original, c71/c72, prefixos, separadores, c10, homógrafos, linha e cartão; revalidar prioridades herdadas

- Registrar divergências e classificação com evidência, sem apagar registros históricos nem corrigir corpus nesta fase

- Recontar cobertura sem duplicação, conservar módulo 0356 parcial após ordinal 7330; 1105/1105 verificados ou bloqueio explícito



| Ciclo | Ordinais | Cabeçalhos | Módulos |

|---|---|---:|---|

| F02-L01 | 6226–6465 | 240 | 0301–0312 |

| F02-L02 | 6466–6705 | 240 | 0313–0324 |

| F02-L03 | 6706–6945 | 240 | 0325–0336 |

| F02-L04 | 6946–7185 | 240 | 0337–0348 |

| F02-L05 | 7186–7330 | 145 | 0349–0356 (parcial) |

Próximo passo: F02-L01: 6226–6465, após F01.


### F03 — Inventário documental definitivo

Estado inicial: **PARCIAL_BLOQUEADA**. Dependências: F01, F02. Unidade: cabeçalhos autônomos documentados. Meta: a determinar; certificado nesta fase: N/D.

- Retomar paginação autorizada no offset 7500, deduplicar fronteiras e registrar primeiro/último ordinal/linha de cada página; não inferir novo ordinal sem evidência

- Inventariar até Ω e comprovar término documental; reconciliar c71/c72/c69, marcadores múltiplos, remissões e subdivisões, sem transformar seção em artigo

- Demonstrar cobertura integral da fonte, não presumir que 780 linhas equivalham a 780 artigos; contar unidades por classificação e registrar lacunas/ambiguidades

Ciclos de até 240 cabeçalhos efetivamente recuperados; interromper no limite documental.

Próximo passo: Somente após F02 e revalidação do cursor; ordinal 7331 não autorizado nem presumido existente.


### F04 — Reconciliação estrutural integral

Estado inicial: **PARCIAL_BLOQUEADA**. Dependências: F02, F03. Unidade: módulos completos confrontados. Meta: 395; certificado nesta fase: N/D.

- Revalidar cobertura dos módulos históricos/indiretos pela fonte e manifesto; mapear cada unidade fonte→linha→cartão→ID, incluindo relações não bijetivas justificadas

- Completar módulo 0356 somente com evidência posterior ao ordinal 7330; prosseguir até 0395, verificar também base monolítica e manifesto sem alterar contagem de módulos por inferência

- Confrontar todos os módulos e todas as linhas duplas; documentar divergências, IDs duplicados, ordem, metadados, remissões e fronteiras; provar ausência de lacunas/duplicações compensatórias ou bloquear

Ciclos de até 240 cabeçalhos; completar módulos somente quando todos os pares estiverem confrontados.

Próximo passo: Cartão 06 do módulo 0356 apenas quando fonte correspondente for comprovada.


### F05 — Certificação censitária definitiva

Estado inicial: **PROVISORIA**. Dependências: F03, F04. Unidade: censo definitivo. Meta: 1; certificado nesta fase: 0.

- Classificar individualmente os 8287 marcadores e 8110 linhas distintos segundo sua função documental; reconciliar com 8109 artigos históricos e os 177 casos de duas marcas

- Determinar N de artigos autônomos com tabela de correspondência, justificativas e contraprova; não assumir que diferenças aritméticas sejam artigos faltantes

- Publicar docs/BDAG_CENSO_LEXICOGRAFICO.json e docs/BDAG_CERTIFICACAO_CENSITARIA.md com metodologia, dados e SHAs; denominador provisório permanece até autorização expressa de substituição

Próximo passo: Após F03/F04; denominador definitivo ainda indeterminado.


### F06 — Saneamento das inconsistências

Estado inicial: **PENDENTE**. Dependências: F05. Unidade: pendências individualizadas resolvidas ou justificadas. Meta: a determinar; certificado nesta fase: N/D.

- Consolidar apontamentos com chave estável, deduplicar categorias sobrepostas, discriminar erro comprovado, variação legítima e incerteza

- Investigar 43 diferenças (6 provisórias), quatro colisões, oito candidatos agrupados e candidatos simples; testar remissões reais, inclusive 7329; verificar fronteiras e pendências herdadas

- Corrigir somente defeitos sustentados pela fonte e com autorização aplicável; preservar IDs quando possível, qualquer alteração de ID/corpus ou incorporação requer escopo autorizado, mapa de migração e regressão

- Resolver ou justificar documentalmente todas as pendências; não certificar enquanto houver controle obrigatório bloqueado

Próximo passo: Inventário de intervenções após censo; total não é soma de categorias sobrepostas.


### F07 — Auditoria filológica integral A–J

Estado inicial: **NAO_CERTIFICADA**. Dependências: F06. Unidade: artigos com AUDITORIA_CONCLUIDA. Meta: a determinar; certificado nesta fase: N/D.

- Aplicar os dez grupos do checklist e fases A–F da Rauditoria por artigo, separando Fonte, Tradução, Análise e GDHAGP

- Ficha por artigo com proveniência, estado, comparação antes/depois, controles A–J, correções ou justificativas, regressão funcional real, SHA, PR e merge verificados

- Publicar na origem; integrador exclusivamente habilitado, em procedimento separado e autorizado, confirma integração em chat-gpt-commits antes de contabilizar AUDITORIA_CONCLUIDA

- Recontar estados por ID e versão; alterações materiais reabrem regressão; 100% somente após todos os artigos do censo definitivo com ficha integrada e zero pendências obrigatórias

Próximo passo: Após F06; ciclos de 100 (5×20), tamanho ajustável se justificado; 8109 é referência histórica, não total final.


### F08 — Certificação final e integração

Estado inicial: **PENDENTE**. Dependências: F07. Unidade: certificação global. Meta: 1; certificado nesta fase: 0.

- Recontar integralmente censo, artigos incorporados, cobertura documental, reconciliação e auditorias concluídas; igualdade com denominadores definitivos por unidade, sem misturar séries

- Regressão global real, dependências, busca, cartões, remissões, acessibilidade, DOM, build e CI vinculados ao SHA; zero falhas/controles obrigatórios pendentes; ausência de teste é bloqueio

- Verificar todas as integrações individuais da F07 e a integração do estado final pelo integrador autorizado, sem exigir nova integração para fichas já comprovadamente integradas

- Publicar docs/BDAG_CERTIFICACAO_FINAL.md com SHAs, metodologia, inventários, decisões, resultados reproduzíveis e pendências inexistentes ou justificativas não obrigatórias

Próximo passo: Somente após F07 e autorização de integração aplicável; não autoriza PR/merge/deploy nesta execução.

## 4. Bloqueio 025 e retomada

Mensagem registrada: `This Project file does not have an authorized raw-byte materialization path.`. Nenhuma tentativa nova de acesso, materialização, paginação, fonte substituta ou contorno enquanto persistir. Checkpoint direto: ordinal 6226, προί̈ημι, linha 64120, módulo 0301, offset 7500; 1105 cabeçalhos já confrontados indiretamente aguardam reconsulta. Último ordinal indireto 7330, linha 72353; pendentes indiretos zero; não existe lote 032 indireto autorizado. Fronteiras Ρ, Σ, Τ e prioridades 6271, 6295, 6296, 6339, 6473, 6474, 6535, 6556, 6557, 6744, 6878, 6887, 7010, 7074, 7075, 7141, 7251, 7252, 7285, 7329 preservadas; reconsultas complementares 5998, 6053, 6110, 6137, 6142. Preservar também todos os apontamentos anteriores referenciados no inventário 031, inclusive συγγενεῦσιν sem c72 e remissões sem validação funcional.

## 5. Protocolo de ciclos e checkpoints

1. Ler HEAD/árvore, plano, manifesto, regras e evidências por SHA; validar dependências e bloqueios. Se HEAD mudou, reconciliar antes de preparar alterações; não sobrescrever trabalho concorrente.

2. Definir escopo fechado e unidade de contagem; registrar fonte, método e limites. Não extrapolar ordinal/offset; não contar módulo parcial como completo. Tratar contagens históricas como fotografias imutáveis e criar série nova para reconsultas diretas e inventário adicional.

3. Executar verificações efetivas; registrar cada evidência, divergência, teste realizado e bloqueio. Se não for possível concluir, publicar somente checkpoint parcial autorizado; preservar trabalho anterior.

4. Persistir checkpoint JSON recuperável e manifesto atualizado; campos obrigatórios: `phase`, `cycle`, `status`, `baseHead`, `baseTree`, `sourceIdentity`, `sourceAccessStatus`, `scope`, `firstOrdinal`, `lastOrdinal`, `firstLine`, `lastLine`, `moduleRange`, `offsetBefore`, `offsetAfter`, `evidenceBlobs`, `deltaByUnit`, `cumulativeBySeries`, `unresolved`, `tests`, `changedPaths`, `nextAuthorized`. Não gravar SHA autorreferente; o registro posterior pode referir o commit efetivo.

5. Comparar integralmente árvores recursivas, caminhos, tipos, modos e SHAs; verificar preservação de inventários, fonte e arquivos fora do escopo. Criar commit com pai verificado, atualizar referência com expected_sha e force=false, recuperar HEAD/árvore e confirmar diff. Nenhuma escrita em main ou outra branch; PR/merge somente integrador habilitado em procedimento separado; nenhum deploy por este plano.

6. Relatar fase e ciclo, resultado real, SHAs, barras separadas por unidade, tentados/concluídos/bloqueados/aguardando integração, testes e próximo passo. Incluir totais BDAG/DGP/LEH/PEREIRA exigidos por Rbdag e método; marcar não verificado quando não consultados. Não anunciar execução futura ou andamento assíncrono por mero texto.

## 6. Controles de auditoria e certificação final

Rauditoria exige dez grupos (A–J na ficha) e fluxo A–F: pré-voo, diagnóstico, correção, regressão, publicação, integração. A–J não é sinônimo de reconciliação. Estados canônicos por artigo: NAO_INICIADA, EM_EXECUCAO, BLOQUEADA, AGUARDANDO_INTEGRACAO, AUDITORIA_CONCLUIDA. Somente o último conta, com evidência individual e integração confirmada. F07 inclui integração individual por procedimento separado; F08 verifica o conjunto e o estado final, não cria dependência circular nem dispensa integração prévia. Contadores independentes: total_incorporado, total_triado, total_verificado_estaticamente, total_cotejado_parcialmente, total_correcoes_publicadas, total_aguardando_integracao, total_auditoria_concluida. Sem testes funcionais reais ou fonte, não certificar. 100% global exige censo definitivo, incorporação completa demonstrada, reconciliação integral, pendências obrigatórias resolvidas, auditorias individuais concluídas e regressão/integração verificadas.

## 7. Próxima ação autorizada

F01 somente: aguardar disponibilização e autorização efetiva de acesso canônico, sem contornar o bloqueio 025. Nenhuma alteração de corpus, ID ou denominador é autorizada por esta formalização. Nenhum novo confronto indireto; nenhuma fase é declarada concluída por criar o plano. Não alterar calendário de automações. Após liberação comprovada, executar F01 e, somente depois de sua aceitação, F02-L01.



## 8. Aditamento — Caminho B, 08/12/2026 (F01-C012)

Por autorização expressa do mantenedor, constitui-se novo testemunho documental canônico prospectivo: anexo direto `A Greek-English Lexicon of the New Testament and Other Early Christian Literature - Frederick William Danker, Walter Bauer(2).html`, ID `file_00000000eebc820e8427dc823f848912`, terceira edição declarada no próprio HTML, 30790409 bytes, SHA-256 `c6fa29903e89691ed4b50d6a0e04f18011de1c4a354b5bb794839351cffac1f2`. Coincidência com candidato histórico não autentica retrospectivamente bytes históricos indisponíveis. Preservam-se o identificador anterior, bloqueio 025 histórico, inventários e evidências, contadores e denominador provisório. O novo testemunho não é PDF nem edição substituta inferida.

A evidência de F01-C012 consta de `docs/BDAG_F01_CHECKPOINT_012_20261208.json`. Recontagem integral dos marcadores, validação de fronteira 7500, cinco reconsultas complementares e confirmação de publicação são requisitos para a liberação. F02-L01, ordinais 6226–6465, módulos 0301–0312, é a próxima etapa, condicionada à confirmação remota do C012 e acesso ao testemunho com SHA-256 verificado. Não há lote 032 indireto nem autorização de mutação lexical, PR, merge, deploy, alteração de denominador ou automação. O restante do plano e Rbdag/Rauditoria permanecem vigentes. A F01 não certifica a auditoria atômica dos cinco artigos nem conclui F02 ou F03.


## 9. Aditamento — Caminho C, 09/12/2026 (recuperação C012 pelo Google Drive)

Por autorização expressa do mantenedor em 09/12/2026, admite-se o Caminho C como via adicional de recuperação dos bytes originais do testemunho prospectivo F01-C012, sem substituir ou revogar os Caminhos anteriores. Pasta Scriptura Lexicon: 12P-NKM-eJCTtWfLTAVlsDMF1uYcKuEUR; subpasta BDAG: 1lu577F54VJNFgfEMWufV0G4cGLsNC6KY; arquivo: https://drive.google.com/file/d/18hEAMjRPJrXKVp9YFb7QpI2xjDfERF9n/view (ID 18hEAMjRPJrXKVp9YFb7QpI2xjDfERF9n). Recuperar pelo conector autorizado do Google Drive em formato original (download_raw_file=true, include_base64=false), sem conversão, normalização, redistribuição ou publicação da fonte. A cada execução, antes de qualquer confronto, calcular SHA-256 dos bytes efetivamente disponíveis, exigir c6fa29903e89691ed4b50d6a0e04f18011de1c4a354b5bb794839351cffac1f2, 30790409 bytes, UTF-8 estrito, sem BOM nem caracteres de substituição, 78663 LF, e revalidar marcadores c71=8287, c72=33661, c69=25, c10=51 e fronteira pertinente (L04: ordinal 6946, linha 69368, σῦκον, ου, τό). Metadados, texto indexado e tamanho isolado não constituem prova binária. A recuperação e os controles acima foram efetivamente repetidos nesta execução por conector e Python. Qualquer divergência ou indisponibilidade bloqueia a certificação, sem contorno de autorização, fonte substituta ou inferência; nova identidade requer autorização expressa. A identidade C012 permanece prospectiva: não autentica retrospectivamente os bytes históricos indisponíveis nem apaga o bloqueio 025. Preservar integralmente Rbdag, Rauditoria (inalterada), plano mestre e Caminho B, checkpoint C012, evidências e pendências anteriores, corpus, IDs, séries, denominadores e offset 7500. Nenhuma fase ou auditoria A–J é certificada pelo mero aditamento. Próxima etapa: F02-L04, ordinais 6946–7185, módulos 0337–0348, após confirmação REST da publicação normativa; manter 720/1105 até certificação efetiva. Exclusivamente chat-gpt-bdag; comparar integralmente árvores, expected_sha e force=false, releitura REST; sem F03, lote indireto 032, alteração lexical, PR, merge, deploy ou automação.
