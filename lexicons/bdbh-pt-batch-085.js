"use strict";
window.ScripturaBDBHpt=window.ScripturaBDBHpt||{};
window.ScripturaBDBHpt.batch085={
  "sourceModule": "bdbh-batch-085",
  "sourceBlobSha": "ab84e117d99088bcf62b575015705e9724a59d95",
  "records": [
    {
      "ordinal": 8401,
      "headword": "מְצִלָּה²",
      "ref": "BDB, מְצִלָּה²",
      "html": "† <big>[<span dir=\"rtl\">מְצִלָּה</span>]</big>  <strong>s.f. sino (</strong>de <em>tilintar</em><strong>)</strong>;—pl. cstr. <span dir=\"rtl\">מְצִלּוֹת הַסּוּס</span> <a data-ref=\"Zechariah 14:20\" href=\"/Zechariah.14.20\">Zc 14:20</a>.",
      "source_blob_sha": "ab84e117d99088bcf62b575015705e9724a59d95",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† [ מְצִלָּה ] s.f. sino ( de tilintar ) ;—pl. cstr. מְצִלּוֹת הַסּוּס Zc 14:20 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-16-085-08401-08402-admissao-parcial.json"
    },
    {
      "ordinal": 8402,
      "headword": "מְצִלְתַּיִם",
      "ref": "BDB, מְצִלְתַּיִם",
      "html": "† <big><span dir=\"rtl\">מְצִלְתַּיִם</span></big>  <strong>s.f.du. címbalos (</strong>aparentemente equivalente posterior de <span dir=\"rtl\">צֶלְצְלִים</span> onde se vejam as referências<strong>)</strong>;—<span dir=\"rtl\">מ׳</span> <a data-ref=\"I Chronicles 13:8\" href=\"/I_Chronicles.13.8\">1 Ch 13:8</a> (‖ <a data-ref=\"II Samuel 6:5\" href=\"/II_Samuel.6.5\">2 S 6:5</a> veja <a data-ref=\"BDB, צֶלְצְלִים\" href=\"/BDB,_צֶלְצְלִים\", dir=\"rtl\">צֶלְצְלִים</a>), <a data-ref=\"I Chronicles 15:19\" href=\"/I_Chronicles.15.19\">15:19</a>; <a data-ref=\"I Chronicles 16:5\" href=\"/I_Chronicles.16.5\">16:5</a>, <a data-ref=\"I Chronicles 16:42\" href=\"/I_Chronicles.16.42\">42</a>; <a data-ref=\"I Chronicles 25:6\" href=\"/I_Chronicles.25.6\">25:6</a>; <a data-ref=\"II Chronicles 5:12\" href=\"/II_Chronicles.5.12\">2 Ch 5:12</a>, <a data-ref=\"II Chronicles 5:13\" href=\"/II_Chronicles.5.13\">13</a>; <a data-ref=\"II Chronicles 29:25\" href=\"/II_Chronicles.29.25\">29:25</a>; <a data-ref=\"Ezra 3:10\" href=\"/Ezra.3.10\">Ezr 3:10</a>; <a data-ref=\"Nehemiah 12:27\" href=\"/Nehemiah.12.27\">Ne 12:27</a>; -<span dir=\"rtl\">תָּ֑יִם</span> <a data-ref=\"I Chronicles 15:16\" href=\"/I_Chronicles.15.16\">1 Ch 15:16</a>, <a data-ref=\"I Chronicles 15:28\" href=\"/I_Chronicles.15.28\">28</a>; <a data-ref=\"I Chronicles 25:1\" href=\"/I_Chronicles.25.1\">25:1</a>.",
      "source_blob_sha": "ab84e117d99088bcf62b575015705e9724a59d95",
      "translation_status": "TRADUCAO_INTEGRAL",
      "collation_status": "COLACIONADO",
      "preview": "† מְצִלְתַּיִם s.f.du. címbalos ( aparentemente equivalente posterior de צֶלְצְלִים onde se vejam as referências ) ;— מ׳ 1 Ch 13:8 (‖ 2 S 6:5 veja צֶלְצְלִים ), 15:19 ; 16:5 , 42 ; 25:6 ; 2 Ch 5:12 , 13 ; 29:25 ; Ezr 3:10 ; Ne 12:27 ; - תָּ֑יִם 1 Ch 15:16 , 28 ; 25:1 .",
      "validation_status": "VALIDADO_ESTATICAMENTE",
      "audit_status": "BLOQUEADA",
      "publication_status": "PUBLICADO_ORIGEM",
      "integration_status": "NAO_INTEGRADO",
      "editorial_evidence": "relatorios/bdbh-pt-2026-12-16-085-08401-08402-admissao-parcial.json"
    }
  ]
};
function overlayBdbhPt085(mod,translations){
  if(!mod||!window.ScripturaBDBHptFormat)throw Error("BDB-H/PT: módulo 085 indisponível");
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
overlayBdbhPt085(window.ScripturaLexicons && window.ScripturaLexicons["bdbh-batch-085"],window.ScripturaBDBHpt.batch085.records);
