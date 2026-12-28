"use strict";
/* BDB-H/PT — normalização canônica da APRESENTAÇÃO, sem alterar a fonte inglesa.
 * Ativa durante scripts/build-on-demand.mjs (não depende de DOM).
 * Fonte, tradução, análise e regras editoriais permanecem camadas distintas.
 */
(function(){
  const bookEntries=[
    ["Genesis","GEN","Gn","Gênesis"],["Exodus","EXO","Êx","Êxodo"],
    ["Leviticus","LEV","Lv","Levítico"],["Numbers","NUM","Nm","Números"],
    ["Deuteronomy","DEU","Dt","Deuteronômio"],["Joshua","JOS","Js","Josué"],
    ["Judges","JDG","Jz","Juízes"],["Ruth","RUT","Rt","Rute"],
    ["I Samuel","1SA","1Sm","Primeiro Livro de Samuel"],
    ["II Samuel","2SA","2Sm","Segundo Livro de Samuel"],
    ["I Kings","1KI","1Rs","Primeiro Livro dos Reis"],
    ["II Kings","2KI","2Rs","Segundo Livro dos Reis"],
    ["I Chronicles","1CH","1Cr","Primeiro Livro de Crônicas"],
    ["II Chronicles","2CH","2Cr","Segundo Livro de Crônicas"],
    ["Ezra","EZR","Ed","Esdras"],["Nehemiah","NEH","Ne","Neemias"],
    ["Esther","EST","Et","Ester"],["Job","JOB","Jó","Jó"],
    ["Psalms","PSA","Sl","Salmos"],["Proverbs","PRO","Pv","Provérbios"],
    ["Ecclesiastes","ECC","Ec","Eclesiastes"],
    ["Song of Songs","SNG","Ct","Cântico dos Cânticos"],
    ["Isaiah","ISA","Is","Isaías"],["Jeremiah","JER","Jr","Jeremias"],
    ["Lamentations","LAM","Lm","Lamentações"],["Ezekiel","EZK","Ez","Ezequiel"],
    ["Daniel","DAN","Dn","Daniel"],["Hosea","HOS","Os","Oseias"],
    ["Joel","JOL","Jl","Joel"],["Amos","AMO","Am","Amós"],
    ["Obadiah","OBA","Ob","Obadias"],["Jonah","JON","Jn","Jonas"],
    ["Micah","MIC","Mq","Miqueias"],["Nahum","NAM","Na","Naum"],
    ["Habakkuk","HAB","Hc","Habacuque"],["Zephaniah","ZEP","Sf","Sofonias"],
    ["Haggai","HAG","Ag","Ageu"],["Zechariah","ZEC","Zc","Zacarias"],
    ["Malachi","MAL","Ml","Malaquias"],
    ["The Book of Maccabees I (Kahana Translation)","1MA","1Mc","Primeiro Livro dos Macabeus"],
    ["The Book of Maccabees II","2MA","2Mc","Segundo Livro dos Macabeus"]
  ];
  const books=new Map(bookEntries.map(row=>[row[0],{id:row[1],abbr:row[2],full:row[3],apocryphal:row[1]==="1MA"||row[1]==="2MA"}]));
  const encode=s=>String(s).replace(/&/g,"&amp;").replace(/"/g,"&quot;")
     .replace(/</g,"&lt;").replace(/>/g,"&gt;");
  const hebrewTip="Forma hebraica citada pelo BDB-H; examine a acepção e o contexto para determinar seu sentido.";
  const aramaicTip="Forma aramaica ou hebraica citada pelo BDB na seção aramaica; examine a acepção e o contexto para determinar seu sentido.";
  const syriacTip="Forma siríaca preservada da fonte comparativa do BDB-H; consulte o contexto da discussão etimológica.";
  const destinations=window.ScripturaBDBHptDestinos;
  if(!destinations)throw Error("BDB-H/PT: tabela de destinos (bdbh-pt-destinos.js) deve preceder o formatador");
  const uxlcNumbering=" Numeração do BDB; no UXLC do Scriptura Lexicon o versículo é ";
  const bibleRef=/^(.+?) (\d+)(?::(\d+))?$/;
  const plainText=s=>String(s).replace(/<[^>]*>/g,"").trim();
  const note=(kind,visible,text)=>'<span class="bdbh-pt-note tooltip-trigger" tabindex="0" data-bdbh-destino="'+kind+'"'
    +' data-tooltip-type="abbr" data-tooltip-label="'+encode(visible)+'" data-tooltip-text="'+encode(text)+'">'+encode(visible)+'</span>';
  /* Indicações "f", "ff", "s.", "ss.", "a"–"d" que acompanham o número no rótulo. */
  function verseSuffix(label,next){
    const both=/\d([a-d])\s*(ff|ss|f|s)\.?$/i.exec(label),part=/\d([a-d]\s*[–-]\s*[a-d])$/i.exec(label);
    if(part)return {text:part[1],spoken:" (partes "+part[1]+")"};
    if(both){const s=/^(?:ff|ss)$/i.test(both[2]);return {text:both[1]+(s?" ss":" s")+(next==="."?"":"."),spoken:" (parte "+both[1]+(s?") e seguintes":") e seguinte")};}
    const m=/\d\s*(?:([a-d])|(ff|ss|e seguintes)\.?|(f|s|e seguinte)\.?)$/i.exec(label);
    if(!m)return {text:"",spoken:""};
    if(m[1])return {text:m[1],spoken:" (parte "+m[1]+")"};
    const dot=next==="."?"":".";
    return m[2]?{text:" ss"+dot,spoken:" e seguintes"}:{text:" s"+dot,spoken:" e seguinte"};
  }
  function lexicalLink(ref,label,originalLabel,sourceRef,sourceHref){
    const aramaic=ref.startsWith("BDB Aramaic, "),lemma=ref.slice(aramaic?13:5);
    const tip=aramaic
      ?"Remissão documental ao verbete BDB-A "+lemma+". Ativar para abrir a entrada no dicionário aramaico."
      :"Remissão ao verbete BDB-H "+lemma+". Ativar para abrir a entrada no próprio Scriptura Lexicon.";
    return '<a class="reference-link bdbh-pt-link bdbh-pt-xref tooltip-trigger" href="#'+(aramaic?"aramaico":"hebraico")+'"'
      +' data-ref="'+encode(sourceRef)+'" data-bdbh-lemma="'+encode(lemma)+'"'+(aramaic?' data-bdbh-dictionary="aramaico"':'')
      +(ref===sourceRef?'':' data-bdbh-destino="lexico"')
      +' data-bdbh-source-href="'+encode(sourceHref)+'"'
      +' data-tooltip-type="hebrew" data-tooltip-label="'+encode(originalLabel)+'"'
      +' data-meanings="'+encode(tip)+'" lang="'+(aramaic?"arc":"he")+'" dir="rtl">'+label+'</a>';
  }
  function transformAnchors(html,ordinal,aramaic){
    const table=(aramaic?window.ScripturaBDBAptDestinos||{}:destinations)[ordinal]||[],seen=new Map();
    return html.replace(/<a\b([^>]*)>([\s\S]*?)<\/a>/gi,function(original,attrs,label,offset){
      const refMatch=attrs.match(/\bdata-ref="([^"]*)"/),urlMatch=attrs.match(/\bhref="([^"]*)"/);
      if(!refMatch||!urlMatch) return original;
      const sourceRef=refMatch[1],sourceHref=urlMatch[1],originalLabel=plainText(label);
      /* Citação sem link na fonte digital, ou ausente dela e transcrita do livro impresso: fora da contagem e da tabela da fonte. */
      const fromPrint=/\bdata-bdbh-impresso=/.test(attrs);
      let nth=0,rule;
      if(fromPrint){
        const v=/^.+? \d+:(\d+)$/.exec(sourceRef),p=/(\d+)\D*$/.exec(originalLabel);
        if(v&&p&&v[1]!==p[1])rule=[sourceRef,0,originalLabel,sourceRef,"versificacao"];
      }else{
        nth=(seen.get(sourceRef)||0)+1;seen.set(sourceRef,nth);
        rule=table.find(row=>row[0]===sourceRef&&row[1]===nth);
      }
      const kind=rule?rule[4]:"",ref=rule?rule[3]:sourceRef;
      const cert=attrs.match(/\bdata-bdbh-verified-ref="([^"]+)"/);
      if(cert&&cert[1]!==ref)throw Error("BDB-H/PT: emenda de destino em desacordo com a tabela, artigo "+ordinal+": "+sourceRef+" → "+cert[1]);
      if(kind==="falso-link")return label;
      if(ref!==null&&/^BDB(?: Aramaic)?, /.test(ref))return lexicalLink(ref,label,originalLabel,sourceRef,sourceHref);
      const external=/^Ben Sira (\d+)(?::(\d+)(?:-(\d+))?)?$/.exec(sourceRef);
      if(external){
        const visible="Eclo "+external[1]+(external[2]?"."+external[2]+(external[3]?"–"+external[3]:""):"")+verseSuffix(originalLabel,html[offset+original.length]).text;
        return note("externo",visible,"Eclesiástico (Ben Sira), citado pelo BDB segundo o texto hebraico; obra externa à Bíblia Hebraica, sem destino no UXLC.");
      }
      if(kind==="ausente-uxlc"){
        const m=bibleRef.exec(sourceRef),v=/(\d+)\D*$/.exec(rule[2]);
        return note(kind,books.get(m[1]).abbr+" "+m[2]+"."+v[1],"Versículo citado pelo BDB segundo a edição de van der Hooght; não consta do texto do UXLC.");
      }
      const crossChapterVerseRange=/^(.+?) (\d+):(\d+)-(\d+):(\d+)$/.exec(ref);
      const chapterRange=/^(.+?) (\d+)-(\d+)$/.exec(ref);
      const match=crossChapterVerseRange||/^(.+?) (\d+)(?::(\d+)(?:-(\d+))?)?$/.exec(ref)||chapterRange;
      if(!match||!books.has(match[1])){
        throw Error("BDB-H/PT: referência sem mapeamento certificado: "+ref);
      }
      const book=books.get(match[1]),chapter=Number(match[2]),chapterEnd=crossChapterVerseRange?Number(match[4]):chapterRange?Number(chapterRange[3]):null;
      const verse=chapterRange?null:(match[3]?Number(match[3]):null),verseEnd=crossChapterVerseRange?Number(match[5]):chapterRange?null:(match[4]?Number(match[4]):null);
      if(!Number.isSafeInteger(chapter)||chapter<1
        ||(chapterEnd!==null&&(!Number.isSafeInteger(chapterEnd)||chapterEnd<chapter))
        ||(verse!==null&&(!Number.isSafeInteger(verse)||verse<1))||(verseEnd!==null&&(!Number.isSafeInteger(verseEnd)||verseEnd<1||(crossChapterVerseRange?chapterEnd===chapter&&verseEnd<verse:verseEnd<verse)))){
        throw Error("BDB-H/PT: capítulo/versículo inválido: "+ref);
      }
      const suffix=chapterEnd!==null||crossChapterVerseRange||verseEnd!==null?{text:"",spoken:""}:verseSuffix(originalLabel,html[offset+original.length]);
      const certified=book.abbr+" "+chapter+(crossChapterVerseRange?"."+verse+"–"+chapterEnd+"."+verseEnd:chapterEnd!==null?"–"+chapterEnd:verse===null?suffix.text:"."+verse+suffix.text+(verseEnd===null?"":"–"+verseEnd));
      let readable=certified,explanation="";
      if(kind==="versificacao"){
        /* Conserva o número impresso pelo BDB e declara o equivalente do UXLC. */
        const printed=/(?:(\d+)\s*[:.]\s*)?(\d+)\D*$/.exec(rule[2]),source=bibleRef.exec(sourceRef);
        readable=book.abbr+" "+(source[3]?(printed[1]||source[2])+"."+printed[2]+suffix.text:printed[2]+suffix.text);
        if(readable!==certified)explanation=uxlcNumbering+chapter+"."+verse+".";
      }else if(kind==="partida"){
        const printed=/(\d+)\D*$/.exec(rule[2])[1];
        readable=/[A-Zψ]/.test(rule[2])?book.abbr+" "+printed:printed;
      }else if(kind==="emenda"||kind==="rotulo"||kind==="contexto"){
        explanation=" Destino verificado pelo conteúdo; a fonte digital do BDB traz "+rule[2]+(kind==="emenda"?"":", ligado a "+sourceRef)+".";
      }
      const full=book.full+(crossChapterVerseRange?", do capítulo "+chapter+", versículo "+verse+", ao capítulo "+chapterEnd+", versículo "+verseEnd
        :chapterEnd!==null?", capítulos "+chapter+" a "+chapterEnd
        :", capítulo "+chapter+(verse===null?suffix.spoken:verseEnd!==null?", versículos "+verse+" a "+verseEnd:", versículo "+verse+suffix.spoken));
      const open=book.apocryphal
        ? (book.id==="1MA"?". A passagem é aberta no leitor da Septuaginta, não na tradução de Kahana citada na fonte BDB.":". A passagem é aberta no texto grego da Septuaginta (Brenton) do Scriptura Lexicon.")
        : chapterEnd!==null
          ? ". Ativar para abrir o início do intervalo no leitor hebraico UXLC do Scriptura Lexicon."
          : ". Ativar para abrir a passagem no leitor hebraico UXLC do Scriptura Lexicon.";
      const prefix=book.apocryphal?"#apocrifos/LXX/":"#escrituras/UXLC/";
      const target=prefix+book.id+"."+chapter+"."+(verse===null?1:verse);
      return '<a class="reference-link bdbh-pt-link bdbh-pt-bible-link tooltip-trigger"'
         +' href="'+target+'" data-ref="'+encode(sourceRef)+'"'
         +(ref!==sourceRef?' data-bdbh-verified-ref="'+encode(ref)+'"':'')
         +(kind?' data-bdbh-destino="'+kind+'"':'')
         +' data-bdbh-source-href="'+encode(sourceHref)+'"'
         +' data-bdbh-citation="'+encode(readable)+'"'
         +' aria-label="'+encode(full)+'"'
         +' data-tooltip-type="abbr" data-tooltip-label="'+encode(readable)+'"'
         +' data-tooltip-text="'+encode(full+open+explanation)+'">'+encode(readable)+'</a>';
    });
  }
  function enrichScriptTokens(html,aramaic){
    const lang=aramaic?"arc":"he",tip=aramaic?aramaicTip:hebrewTip;
    // Primeiro, preservar a direção da escrita original em cada span existente.
    html=html.replace(/<span\s+dir="rtl">([\s\S]*?)<\/span>/gi,function(original,content){
      if(/[\u0590-\u05ff]/u.test(content)){
        return '<span class="hebrew hebrew-token bdbh-pt-hebrew tooltip-trigger" lang="'+lang+'" dir="rtl"'
          +' tabindex="0" data-tooltip-type="hebrew" data-tooltip-label="'+encode(content.replace(/<[^>]*>/g,""))+'"'
          +' data-meanings="'+encode(tip)+'">'+content+'</span>';
      }
      if(/[\u0700-\u074f]/u.test(content)){
        return '<span class="syriac syriac-token bdbh-pt-syriac tooltip-trigger" lang="syr" dir="rtl"'
          +' tabindex="0" data-tooltip-type="syriac" data-tooltip-label="'+encode(content.replace(/<[^>]*>/g,""))+'"'
          +' data-meanings="'+encode(syriacTip)+'">'+content+'</span>';
      }
      return original;
    });
    // Termos hebraicos fora de spans também recebem gatilhos, sem duplicar
    // os já tratados e sem inserir elementos dentro de atributos ou âncoras.
    const pieces=html.match(/<[^>]*>|[^<]+/g)||[],stack=[];
    const safeTag=(tag)=>tag.toLowerCase();
    const out=[];
    for(const piece of pieces){
      if(piece[0]==="<"){
        const match=/^<\s*(\/?)\s*([a-z][\w-]*)\b/i.exec(piece);
        if(match){
          const closing=!!match[1],name=safeTag(match[2]);
          if(closing){
            for(let i=stack.length-1;i>=0;i--){if(stack[i].name===name){stack.length=i;break;}}
          }else if(!/^(?:br|hr|img|input|meta|link|wbr)$/i.test(name)&&!piece.endsWith("/>")){
            stack.push({name,protected:(name==="a"||/\bbdbh-pt-hebrew\b/.test(piece)||/\bbdbh-pt-syriac\b/.test(piece))});
          }
        }
        out.push(piece);
      }else if(/[\u0590-\u05ff]/u.test(piece)&&!stack.some(item=>item.protected)){
        out.push(piece.replace(/[\u0590-\u05ff]+(?:\s+[\u0590-\u05ff]+)*/gu,function(word){
          return '<bdi class="hebrew hebrew-token bdbh-pt-hebrew tooltip-trigger" lang="'+lang+'" dir="rtl"'
            +' tabindex="0" data-tooltip-type="hebrew" data-tooltip-label="'+encode(word)+'"'
            +' data-meanings="'+encode(tip)+'">'+word+'</bdi>';
        }));
      }else out.push(piece);
    }
    return out.join("");
  }
  function format(html,record){
    if(!record||record.translation_status!=="TRADUCAO_INTEGRAL")throw Error("BDB-H/PT: tradução não integral");
    const aramaic=/^BDB Aramaic, /.test(record.ref||"");
    const converted=enrichScriptTokens(transformAnchors(String(html),record.ordinal,aramaic),aramaic);
    if(/<a\b[^>]*\shref="\//.test(converted))throw Error("BDB-H/PT: rota importada não corrigida");
    return converted;
  }
  /* Situação editorial exibida. Só auditoria feita por agente distinto do revisor é "independente". */
  function statusLabel(record){
    if(record.collation_status!=="COLACIONADO")return "Tradução portuguesa — revisão editorial pendente";
    if(record.review_status==="AUDITORIA_INDEPENDENTE")return "Tradução portuguesa — revista, com auditoria independente";
    if(record.review_status==="REVISAO_E_AUDITORIA_COMBINADAS")return "Tradução portuguesa — revisão e auditoria combinadas";
    if(record.review_status==="PENDENCIA_DOCUMENTADA")return "Tradução portuguesa — revista, com um ponto ilegível no livro impresso";
    return "Tradução portuguesa — colacionada (auditoria pendente)";
  }
  window.ScripturaBDBHptFormat=Object.freeze({format,statusLabel,bookEntries});
})();
