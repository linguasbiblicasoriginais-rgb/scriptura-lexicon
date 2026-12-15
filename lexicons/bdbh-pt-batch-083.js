"use strict";
window.ScripturaBDBHpt=window.ScripturaBDBHpt||{};
window.ScripturaBDBHpt.batch083={
  "sourceModule": "bdbh-batch-083",
  "sourceBlobSha": "729cf7ab428c55b8bb9df6e0f1f2a560447b8410",
  "records": [
    {
      "ordinal": 8201,
      "headword": "צֵאָה",
      "ref": "BDB, צֵאָה",
      "html": "<big>[<span dir=\"rtl\">צֵאָה</span>], <span dir=\"rtl\">צֹאָה</span></big>  [<span dir=\"rtl\">צֹאִי</span>]] v. <a data-ref=\"BDB, צוא\" href=\"/BDB,_צוא\", dir=\"rtl\">צוא</a>.",
      "source_blob_sha": "729cf7ab428c55b8bb9df6e0f1f2a560447b8410",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "[ צֵאָה ], צֹאָה [ צֹאִי ]] v. צוא .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-15-083-08201-08203-admissao-parcial.json"
    },
    {
      "ordinal": 8203,
      "headword": "צאן",
      "ref": "BDB, צאן",
      "html": "<big><big><span dir=\"rtl\">צאן</span></big></big>  <strong>(</strong>√ do seguinte; Dl<sup>Pr; 87 f.</sup>; <sup>HWB</sup> cf. assírio <em>ṣênu</em>, adj., <em>bom, dócil;</em> Thes (cf. Lag<sup>BN 136</sup>) cf. <span dir=\"rtl\">יָצָא</span> [como πρόβατον de προβαίνω]; assírio <em>ṣênu</em> = BH <span dir=\"rtl\">צֹאן</span>, e assim também NH id., MI<sup>31</sup> <span dir=\"rtl\">צאן</span>; árabe <span dir=\"rtl\">ضَأْنٌ</span> id.<em>;</em> TelAm <em>ṣunu</em> é cananeu segundo Zim<sup> ZA vi (1891), 156</sup>; aramaico <span dir=\"rtl\">עָנָא</span>, <span dir=\"rtl\">ܥܳܢܳܐ</span>, e talvez palm. <span dir=\"rtl\">ענא</span><strong>)</strong>.",
      "source_blob_sha": "729cf7ab428c55b8bb9df6e0f1f2a560447b8410",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "צאן ( √ do seguinte; Dl Pr; 87 f. ; HWB cf. assírio ṣênu , adj., bom, dócil; Thes (cf. Lag BN 136 ) cf. יָצָא [como πρόβατον de προβαίνω]; assírio ṣênu = BH צֹאן , e assim também NH id., MI 31 צאן ; árabe ضَأْنٌ id. ; TelAm ṣunu é cananeu segundo Zim ZA vi (1891), 156 ; aramaico עָנָא , ܥܳܢܳܐ , e talvez palm. ענא ) .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-15-083-08201-08203-admissao-parcial.json"
    }
  ]
};

function overlayBdbhPt083(mod,translations){
  if(!mod||!window.ScripturaBDBHptFormat)throw Error("BDB-H/PT: módulo 083 indisponível");
  const count=mod.sourceRecords.length;
  for(const item of translations){
    if(item.translation_status!=="TRADUCAO_INTEGRAL")throw Error("BDB-H/PT: registro incompleto "+item.ordinal);
    const re=new RegExp('<article id="([^"]+)"[^>]*data-bdbh-ordinal="'+item.ordinal+'"[^>]*>');
    const match=mod.cardsHtml.match(re);
    if(!match)throw Error("BDB-H/PT: artigo ausente "+item.ordinal);
    const id=match[1],start=mod.cardsHtml.indexOf(match[0]),end=mod.cardsHtml.indexOf("</article>",start);
    if(end<0)throw Error("BDB-H/PT: artigo não fechado "+item.ordinal);
    const card=mod.cardsHtml.slice(start,end+10),sourceStart=card.indexOf('<section class="entry-section" lang="en">');
    const sourceEnd=card.indexOf("</section>",sourceStart);
    if(sourceStart<0||sourceEnd<0||card.indexOf('<section class="entry-section" lang="en">',sourceStart+1)>=0)throw Error("BDB-H/PT: seção inglesa ambígua "+item.ordinal);
    const english=card.slice(sourceStart,sourceEnd+10);
    const status=item.collation_status==="COLACIONADO"?"COLACIONADO":"REVISAO";
    const label=status==="COLACIONADO"?"Tradução portuguesa — colacionada (auditoria pendente)":"Tradução portuguesa — revisão editorial pendente";
    let portuguese=window.ScripturaBDBHptFormat.format(item.html,item);
    const section='<section class="entry-section bdbh-pt-section" lang="pt-BR" data-bdbh-ui="2026-11-15" data-bdbh-pt-state="'+status+'">'
      +'<div class="section-title">'+label+'</div><div class="entry-text">'+portuguese+'</div></section>';
    const clean=card.replace(english,section);
    if(clean.includes('Fonte original (inglês) — Brown–Driver–Briggs'))throw Error("BDB-H/PT: inglês duplicado "+item.ordinal);
    mod.cardsHtml=mod.cardsHtml.slice(0,start)+clean+mod.cardsHtml.slice(end+10);
    const at=mod.rowsHtml.indexOf('data-target="'+id+'"');
    if(at<0)throw Error("BDB-H/PT: linha ausente "+item.ordinal);
    const rowStart=mod.rowsHtml.lastIndexOf("<tr ",at),rowEnd=mod.rowsHtml.indexOf("</tr>",at)+5;
    if(rowStart<0||rowEnd<5)throw Error("BDB-H/PT: linha malformada "+item.ordinal);
    let row=mod.rowsHtml.slice(rowStart,rowEnd);
    if(!row.includes("data-bdbh-pt-row")){
      const esc=v=>v.replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
      row=row.replace('class="search-row"','class="search-row" data-bdbh-pt-row="'+status+'"');
      row=row.replace(/data-search="([^"]*)"/,(m,s)=>'data-search="'+s+" "+esc(item.preview)+'"');
      const tdStart=row.indexOf('<td lang="en">'),tdEnd=row.indexOf("</td>",tdStart)+5;
      if(tdStart<0||tdEnd<5)throw Error("BDB-H/PT: busca inglesa não encontrada "+item.ordinal);
      row=row.slice(0,tdStart)+'<td lang="pt-BR">'+esc(item.preview)+'</td>'+row.slice(tdEnd);
      mod.rowsHtml=mod.rowsHtml.slice(0,rowStart)+row+mod.rowsHtml.slice(rowEnd);
    }
  }
  if(mod.sourceRecords.length!==count)throw Error("BDB-H/PT: fontes inglesas alteradas");
}
overlayBdbhPt083(window.ScripturaLexicons && window.ScripturaLexicons["bdbh-batch-083"],window.ScripturaBDBHpt.batch083.records);
