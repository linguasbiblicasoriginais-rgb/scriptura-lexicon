"use strict";
window.ScripturaBDBHpt=window.ScripturaBDBHpt||{};
window.ScripturaBDBHpt.batch081={
  "sourceModule": "bdbh-batch-081",
  "sourceBlobSha": "80ddfea5be56d143eda0849287cd5159abc408ae",
  "records": [
    {
      "ordinal": 8001,
      "headword": "פָּעַם",
      "ref": "BDB, פָּעַם",
      "html": "† <big><big>[<span dir=\"rtl\">פָּעַם</span>]</big></big>  <strong>vb. impelir, impulsionar (</strong>prov. orig. <em>golpear, bater</em>, v. derivados, e Ph. <span dir=\"rtl\">פעם</span> <em>pé</em><strong>)</strong>;—<br><strong>Qal</strong>  Inf. cstr. sf. <span dir=\"rtl\">לְפַעֲמוֹ</span> <a data-ref=\"Judges 13:25\" href=\"/Judges.13.25\">Ju 13:25</a> o espírito de <span dir=\"rtl\">י׳</span> começou <em>a impeli-lo</em>.<br><strong>Niph.</strong>  <em>estar perturbado</em>, Pf. 1 s. <span dir=\"rtl\">נִפְעַמְתִּי</span> <a data-ref=\"Psalms 77:5\" href=\"/Psalms.77.5\">ψ 77:5</a>; Impf. 3 fs. <span dir=\"rtl\">וַתִּפָּ֫עֶם רוּחוֹ</span> <a data-ref=\"Genesis 41:8\" href=\"/Genesis.41.8\">Gn 41:8</a> <a data-ref=\"Daniel 2:3\" href=\"/Daniel.2.3\">Dn 2:3</a>; assim também<br><strong>Hithp.</strong>  Impf. 3 fs. <span dir=\"rtl\">וַתִּתְפָּ֫עֶם רוּחוֹ</span> <a data-ref=\"Daniel 2:1\" href=\"/Daniel.2.1\">Dn 2:1</a>.",
      "source_blob_sha": "80ddfea5be56d143eda0849287cd5159abc408ae",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† [ פָּעַם ] vb. impelir, impulsionar ( prov. orig. golpear, bater , v. derivados, e Ph. פעם pé ) ;— Qal Inf. cstr. sf. לְפַעֲמוֹ Ju 13:25 o espírito de י׳ começou a impeli-lo . Niph. estar perturbado , Pf. 1 s. נִפְעַמְתִּי ψ 77:5 ; Impf. 3 fs. וַתִּפָּ֫עֶם רוּחוֹ Gn 41:8 Dn 2:3 ; assim também Hithp. Impf. 3 fs. וַתִּתְפָּ֫עֶם רוּחוֹ Dn 2:1 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-13-08001-admissao-parcial.json"
    }
  ]
};
function overlayBdbhPt081(mod,translations){
  if(!mod||!window.ScripturaBDBHptFormat)throw Error("BDB-H/PT: módulo 081 indisponível");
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
overlayBdbhPt081(window.ScripturaLexicons && window.ScripturaLexicons["bdbh-batch-081"],window.ScripturaBDBHpt.batch081.records);
