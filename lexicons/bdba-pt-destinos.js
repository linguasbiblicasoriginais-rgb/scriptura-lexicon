"use strict";
/* BDB-A/PT: tabela verificada de destinos, por ocorrência.
 * Cada linha: ordinal do artigo -> [[data-ref da fonte, n-ésima ocorrência desse data-ref no artigo,
 *   rótulo impresso, destino verificado (null = sem destino), tipo]].
 * A fonte inglesa (sourceRecords) permanece intacta; aqui só se registra o destino.
 * Tipos:
 *   versificacao   o BDB cita outra numeração (van der Hooght/Baer/Ginsburg/Sefaria); o texto visível
 *                  conserva o número do BDB e o link abre o versículo equivalente do UXLC;
 *   rotulo         o rótulo impresso está certo e o data-ref digital está errado;
 *   emenda         o número impresso/digitalizado não corresponde ao texto citado; destino provado pelo conteúdo;
 *   contexto       referência abreviada ("v 12", "7:18") que a fonte digital atribuiu ao livro/capítulo errado;
 *   partida        citação única que a fonte digital partiu em dois links;
 *   falso-link     número que não é referência bíblica (gramática, bibliografia, medidas);
 *   ausente-uxlc   versículo inexistente no texto do UXLC;
 *   lexico         remissão cujo rótulo impresso nomeia outro verbete existente do BDB. */
window.ScripturaBDBAptDestinos=Object.freeze({

});
