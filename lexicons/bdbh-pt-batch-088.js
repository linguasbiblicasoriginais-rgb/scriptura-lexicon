"use strict";
window.ScripturaBDBHpt=window.ScripturaBDBHpt||{};
window.ScripturaBDBHpt.batch088={
  "sourceModule": "bdbh-batch-088",
  "sourceBlobSha": "f1e4458c9c67a5af05da4b3ac1d5d1e031c9f70b",
  "records": [
    {
      "ordinal": 8701,
      "headword": "מִקְוֶה",
      "ref": "BDB, מִקְוֶה",
      "html": "† I. <big><span dir=\"rtl\">מִקְוֶה</span></big>  <strong>s.</strong>[<strong>m.</strong>] <strong>esperança</strong>;—abs. <span dir=\"rtl\">מ׳</span> <a data-ref=\"I Chronicles 29:15\" href=\"/I_Chronicles.29.15\">1 Ch 29:15</a> <a data-ref=\"Ezra 10:2\" href=\"/Ezra.10.2\">Ezr 10:2</a>; constr. na expressão <span dir=\"rtl\">מִקְוֵה יִשְׂרָאֵל</span>, epíteto de <span dir=\"rtl\">י׳</span>, <a data-ref=\"Jeremiah 14:8\" href=\"/Jeremiah.14.8\">Je 14:8</a>; <a data-ref=\"Jeremiah 17:13\" href=\"/Jeremiah.17.13\">17:13</a>, cf. <a data-ref=\"Jeremiah 50:7\" href=\"/Jeremiah.50.7\">50:7</a>.",
      "source_blob_sha": "f1e4458c9c67a5af05da4b3ac1d5d1e031c9f70b",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† I. מִקְוֶה s. [ m. ] esperança ;—abs. מ׳ 1 Ch 29:15 Ezr 10:2 ; constr. na expressão מִקְוֵה יִשְׂרָאֵל , epíteto de י׳ , Je 14:8 ; 17:13 , cf. 50:7 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-17-088-08701-08702-admissao-parcial.json"
    },
    {
      "ordinal": 8702,
      "headword": "תִּקְוָה",
      "ref": "BDB, תִּקְוָה",
      "html": "† I. <big>[<span dir=\"rtl\">תִּקְוָה</span>]</big>  <strong>s.f. cordão (</strong>cf. √ <em>ad init</em>.<strong>)</strong>;—constr. <span dir=\"rtl\">הַשָּׁנִי (חוּט) תִּקְוַת</span> <a data-ref=\"Joshua 2:18\" href=\"/Joshua.2.18\">Jos 2:18</a>, <a data-ref=\"Joshua 2:21\" href=\"/Joshua.2.21\">21</a>.",
      "source_blob_sha": "f1e4458c9c67a5af05da4b3ac1d5d1e031c9f70b",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† I. [ תִּקְוָה ] s.f. cordão ( cf. √ ad init . ) ;—constr. הַשָּׁנִי (חוּט) תִּקְוַת Jos 2:18 , 21 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-17-088-08701-08702-admissao-parcial.json"
    }
  ]
};

function overlayBdbhPt088(mod,translations){
  if(!mod||!window.ScripturaBDBHptFormat)throw Error("BDB-H/PT: módulo 088 indisponível");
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
overlayBdbhPt088(window.ScripturaLexicons && window.ScripturaLexicons["bdbh-batch-088"],window.ScripturaBDBHpt.batch088.records);
