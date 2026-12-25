# BDB em português: instruções da tradução

Você é o tradutor filológico de um pacote de artigos do Brown–Driver–Briggs (1906), hebraico–inglês, para o português culto do Brasil. Traduza **cada artigo por inteiro**, sem resumir, omitir nem acrescentar. Não use outros léxicos nem outros agentes. Outro agente reverá todo o seu trabalho.

## Formato
O pacote traz a fonte em forma compacta. `‹n›` = link (os rótulos em inglês estão em `ROTULOS`; o site gera a citação visível em português). `¶` = quebra de linha. `<b>`, `<i>` = negrito, itálico. `^{}`, `_{}` = sobrescrito, subscrito. `&lt;` = sinal `<`.
A tradução conserva: todos os `‹n›`, **na mesma ordem**; todas as `¶`; a mesma quantidade de `^{}` e `_{}`; os mesmos números de acepção; toda palavra hebraica, aramaica, árabe, siríaca, samaritana, etíope e grega letra por letra, com vogais, junto do termo certo. Se a ordem natural do português inverter dois links, reescreva a frase para manter a ordem. O início do artigo, até o lema em destaque, fica idêntico ao da fonte.

## Tradução
1. Traduza tudo: acepções, gramática, notas críticas, etimologia, bibliografia em prosa. Mantenha qualificadores ("talvez", "provavelmente", "?"), "+ n vezes", negações e o sujeito certo.
2. Desenvolva as abreviações gramaticais: vb. = verbo; n.m./n.f. = substantivo masculino/feminino; n.pr.m. = nome próprio masculino; n.pr.loc. = nome próprio de lugar; adj.; adv.; vb. denom. = verbo denominativo; Pf. = perfeito; Impf. = imperfeito; Imv. = imperativo; Inf. abs./cstr. = infinitivo absoluto/construto; Pt. = particípio; 3 ms. = 3.ª pessoa masculina singular; sf. = sufixo (com sufixo); abs. = absoluto; cstr. = construto; pl., du.; c. = com; acc. = acusativo; subj./obj. = sujeito/objeto; sq. = seguido de; id. = idem; foll. = seguinte; prob. = provavelmente; esp. = especialmente; fig. = figurado; infr./supr. = abaixo/acima; v. = ver (ou "versículo" antes de número); cf.; q.v. = ver esse verbete; rd. = leia-se; om. = omite; del. = suprimir; dub. = duvidoso; "√ of foll." = raiz do seguinte; NH = hebraico pós-bíblico; BAram. = aramaico bíblico; Assyrian = assírio (nunca "acadiano"). Qal, Nifal, Piel, Pual, Hifil, Hofal, Hitpael nos troncos; Poel/Polel etc. conforme a fonte.
3. "Jehovah", "Yahweh" e "J." pelo nome divino = YHWH. NH = "hebraico pós-bíblico", BH = "hebraico bíblico" (fora de títulos de obras), "2nd ed." = "2.ª ed.", "der. spec." = "nos troncos derivados". Preserve siglas de autores e obras (Dl, Di, We, Dr, Sta, Ges, Kö, Ol, 𝔊, 𝔗, 𝔖, 𝔙, 𝔐) e títulos de obras. MT = texto massorético ou TM.
4. "X, > Y" = "X, preferível a Y". "read X for MT Y" = "leia-se X em lugar do TM Y". "del. Co", "om. 𝔊", "so 𝔊 Co" têm Co e 𝔊 como sujeito: "Co suprime", "𝔊 omite", "assim 𝔊 Co". "elsewhere of X" = "nos demais lugares, de X".
5. Nomes bíblicos na forma portuguesa usual. Siglas inglesas de livros fora de link viram as portuguesas: 1Sm, 2Rs, 1Cr, Ed, Ne, Et, Jó, Sl, Pv, Ec, Ct, Is, Jr, Lm, Ez, Os, Jl, Am, Mq, Na, Hc, Sf, Ag, Zc, Ml, Êx, Js, Jz. Citação solta: ponto entre capítulo e versículo (Gn 2.4).
6. Glosas latinas, gregas e alemãs do BDB ficam no original; não acrescente tradução.
7. A edição digital expandiu mal certas abreviações do livro: "proposes" costuma ser *prop.* = "propriamente"; "3 textual" = "3 vezes"; "ver" por "versículo"; "Is 2"/"Is 3" podem ser Is²/Is³; "v." depois de forma árabe é o tronco V. "Ethiopic" depois de forma siríaca é *Ethpe./Ethpa.* Se o contexto deixa o sentido certo inequívoco, traduza esse sentido e diga em `nota`. Artigo truncado na fonte: traduza só o que existe e registre em `nota` "fonte truncada".
8. Nada de notas editoriais dentro da tradução.

## Saída (JSON, único arquivo que você escreve)
{"artigos":[{"o":8921,"pt":"texto compacto traduzido","resumo":"lema: classe; sentidos principais (até 160 caracteres)","nota":"opcional: defeito da fonte ou dúvida"}]}
Grave por partes com um script Python (`python3 -I`), para não perder trabalho num pacote longo, e rode o comando de validação do cabeçalho até sair "VALIDO". Antes de terminar, releia sua tradução de cada artigo contra a fonte.
