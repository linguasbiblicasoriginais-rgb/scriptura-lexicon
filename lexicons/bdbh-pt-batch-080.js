"use strict";
window.ScripturaBDBHpt=window.ScripturaBDBHpt||{};
window.ScripturaBDBHpt.batch080={
  "sourceModule": "bdbh-batch-080",
  "sourceBlobSha": "8814ebceb334a0126ab2a45e089095d322990279",
  "records": [
    {
      "ordinal": 7901,
      "headword": "פְּלַגָּה",
      "ref": "BDB, פְּלַגָּה",
      "html": "† <big>[<span dir=\"rtl\">פְּלַגָּה</span>]</big>  <strong>n.f. 1. curso de água</strong>. <strong>2. divisão</strong>;—pl. <span dir=\"rtl\">פְּלַגּוֹת</span>:<br><strong>1.</strong>  <em>cursos de água</em> <a data-ref=\"Job 20:17\" href=\"/Job.20.17\">Jb 20:17</a>.<br><strong>2.</strong>  <em>divisões, seções</em> de tribo, <span dir=\"rtl\">פ׳</span> cstr. <a data-ref=\"Judges 5:15\" href=\"/Judges.5.15\">Ju 5:15</a>, <a data-ref=\"Judges 5:16\" href=\"/Judges.5.16\">16</a> (ler talvez <span dir=\"rtl\">פְּלֻגּוֹת</span>, v. seguinte), > <em>cursos de água</em>.",
      "source_blob_sha": "8814ebceb334a0126ab2a45e089095d322990279",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† [ פְּלַגָּה ] n.f. 1. curso de água . 2. divisão ;—pl. פְּלַגּוֹת : 1. cursos de água Jb 20:17 . 2. divisões, seções de tribo, פ׳ cstr. Ju 5:15 , 16 (ler talvez פְּלֻגּוֹת , v. seguinte), > cursos de água .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-11-07901-07903-admissao-parcial.json"
    },
    {
      "ordinal": 7902,
      "headword": "פְּלֻגָּה",
      "ref": "BDB, פְּלֻגָּה",
      "html": "† <big>[<span dir=\"rtl\">פְּלֻגָּה</span>]</big>  <strong>n.f. divisão</strong> (= <span dir=\"rtl\">מַחֲלֹקֶת</span> q.v.), de sacerdotes, para o serviço;—pl. cstr. <span dir=\"rtl\">פְּלֻגּוֹת</span> <a data-ref=\"II Chronicles 35:5\" href=\"/II_Chronicles.35.5\">2 Ch 35:5</a>.",
      "source_blob_sha": "8814ebceb334a0126ab2a45e089095d322990279",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† [ פְּלֻגָּה ] n.f. divisão (= מַחֲלֹקֶת q.v.), de sacerdotes, para o serviço;—pl. cstr. פְּלֻגּוֹת 2 Ch 35:5 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-11-07901-07903-admissao-parcial.json"
    },
    {
      "ordinal": 7903,
      "headword": "מִפְלַגָּה²",
      "ref": "BDB, מִפְלַגָּה²",
      "html": "† <big>[<span dir=\"rtl\">מִפְלַגָּה</span>]</big>  <strong>n.f. id.</strong>; pl. abs. <span dir=\"rtl\">מִפְלַגּוֹת</span> <a data-ref=\"II Chronicles 35:12\" href=\"/II_Chronicles.35.12\">2 Ch 35:12</a>.",
      "source_blob_sha": "8814ebceb334a0126ab2a45e089095d322990279",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† [ מִפְלַגָּה ] n.f. id. ; pl. abs. מִפְלַגּוֹת 2 Ch 35:12 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-11-07901-07903-admissao-parcial.json"
    }
  ]
};
function overlayBdbhPt080(mod,translations){
  if(!mod||!window.ScripturaBDBHptFormat)throw Error("BDB-H/PT: módulo 080 indisponível");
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
overlayBdbhPt080(window.ScripturaLexicons && window.ScripturaLexicons["bdbh-batch-080"],window.ScripturaBDBHpt.batch080.records);
