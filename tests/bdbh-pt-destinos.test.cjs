"use strict";
/* BDB-H/PT e BDB-A/PT: integridade dos links bíblicos e lexicais de todos os artigos traduzidos.
 * Uso: node tests/bdbh-pt-destinos.test.cjs   (raiz do repositório) */
const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const read=f=>fs.readFileSync(f,"utf8");
function context(files){
  const c=vm.createContext({console,document:{addEventListener(){}}});c.window=c;
  for(const f of files)vm.runInContext(read(f),c,{filename:f});
  return c;
}
const manifest=JSON.parse(read("lexicon-modules.json"));
const bdbh=manifest.filter(f=>/lexicons\/bdb[ah]-/.test(f));
const overlays=fs.readdirSync("lexicons").filter(f=>/^bdb[ah]-pt-batch-\d+\.js$/.test(f)).map(f=>"lexicons/"+f);
// 1. Manifesto: todo módulo traduzido está listado, uma vez, depois da fonte, da tabela e do formatador.
for(const f of overlays){
  assert.equal(manifest.filter(x=>x===f).length,1,"manifesto: "+f);
  for(const before of [f.replace("-pt-","-"),f.replace(/batch-\d+/,"destinos"),"lexicons/bdbh-pt-ui.js"])
    assert.ok(manifest.indexOf(before)>=0&&manifest.indexOf(before)<manifest.indexOf(f),"ordem: "+before+" < "+f);
}
const c=context(bdbh);
const aramaic=context(manifest.filter(f=>/lexicons\/bdba-batch-/.test(f)));
const sources=lex=>Object.values(lex.ScripturaLexicons).flatMap(m=>m.sourceRecords||[]);
const cards=new Set();
const src=sources(c).filter(r=>!r.source_ref.startsWith("BDB Aramaic, ")),headwords=new Set([...src,...sources(aramaic)].map(r=>r.source_ref));
// O leitor de remissões calcula o cartão a partir da referência: a fórmula deve valer para todos os verbetes.
for(const [lex,prefix,files] of [[c,"entry-bdbh-",/lexicons\/bdbh-batch-/],[aramaic,"entry-bdba-",/lexicons\/bdba-batch-/]]){
  const text=manifest.filter(f=>files.test(f)).map(read).join("");
  for(const {source_ref} of lex===c?src:sources(lex)){
    const id=prefix+require("node:crypto").createHash("sha256").update(source_ref).digest("hex").slice(0,20);
    cards.add(id);
  }
  const real=new Set(text.match(new RegExp(prefix+"[0-9a-f]{20}","g")));
  for(const id of cards)if(id.startsWith(prefix))assert.ok(real.has(id),"cartão inexistente: "+id);
}
const SECTIONS=[["BDB-H/PT",src,c.ScripturaBDBHptDestinos,c.ScripturaBDBHpt,11015],["BDB-A/PT",sources(aramaic),c.ScripturaBDBAptDestinos,c.ScripturaBDBApt,863]];
// 2. Versículos realmente existentes no UXLC.
const uxlc=context(fs.readdirSync("scriptures/texts").filter(f=>/^uxlc-.*\.js$/.test(f)).map(f=>"scriptures/texts/"+f));
const verses=new Set();
(function collect(){
  const corpus=uxlc.ScripturaScriptureTexts.UXLC;
  for(const [book,chapters] of Object.entries(corpus))for(const [chapter,list] of Object.entries(chapters)){
    verses.add(book+"."+chapter);
    for(const key of Object.keys(list))verses.add(book+"."+chapter+"."+key);
  }
})();
assert.ok(verses.size>23000,"corpus UXLC incompleto: "+verses.size);
const ids=new Map(c.ScripturaBDBHptFormat.bookEntries.map(r=>[r[0],r[1]]));
const printed=/<a data-bdbh-impresso="1"[^>]*>/g; // citações sem link na fonte digital, ou que só o livro impresso traz
const anchors=html=>Array.from(html.replace(printed,"").matchAll(/<a\b[^>]*?\bdata-ref="([^"]*)"[^>]*>/g),m=>m[1]);
for(const [name,src,destinos,translated,total] of SECTIONS){
// 3. Tabela: cada linha corresponde a uma ocorrência da fonte e a um destino existente.
let rows=0;
for(const [ordinal,list] of Object.entries(destinos)){
  const refs=anchors([].concat(src[ordinal-1].text_html).join(""));
  const keys=new Set();
  for(const [ref,nth,label,target,kind] of list){
    rows++;const where="artigo "+ordinal+" "+ref+" #"+nth;
    assert.ok(refs.filter(r=>r===ref).length>=nth,"ocorrência ausente na fonte: "+where);
    assert.ok(!keys.has(ref+"#"+nth),"linha duplicada: "+where);keys.add(ref+"#"+nth);
    assert.equal(target===null,kind==="falso-link"||kind==="ausente-uxlc","destino/tipo: "+where);
    if(target===null)continue;
    if(kind==="lexico"){assert.ok(headwords.has(target),"verbete inexistente: "+where+" → "+target);continue;}
    /* Intervalo: as duas pontas têm de existir (A:b-c, A-B ou A:b-C:d). */
    const range=/^(.+?) (\d+)(?::(\d+))?-(?:(\d+):)?(\d+)$/.exec(target);
    if(range){
      const end=range[3]?(range[4]||range[2])+"."+range[5]:range[5];
      for(const point of [range[2]+(range[3]?"."+range[3]:""),end])
        assert.ok(verses.has(ids.get(range[1])+"."+point),"intervalo inexistente: "+where+" → "+target);
      continue;
    }
    const m=/^(.+?) (\d+)(?::(\d+))?$/.exec(target);
    assert.ok(verses.has(ids.get(m[1])+"."+m[2]+(m[3]?"."+m[3]:"")),"versículo inexistente: "+where+" → "+target);
  }
}
// 4. Traduções: mesmas âncoras da fonte e todo link com destino real.
const count={articles:0,anchors:0,bible:0,lexical:0,plain:0,external:0,absent:0,apocryphal:0,printed:0};
for(const overlay of Object.values(translated))for(const record of overlay.records){
  const where="artigo "+record.ordinal,source=[].concat(src[record.ordinal-1].text_html).join("");
  count.articles++;
  assert.equal(src[record.ordinal-1].source_ref,record.ref,where);
  const refs=anchors(source);
  assert.deepEqual(anchors(record.html),refs,"âncoras diferentes da fonte: "+where);
  assert.ok(!/data-bdbh-(?:suspended|verified-ref)|unresolved-(?:x?ref)/.test(record.html),"link suspenso: "+where);
  const shown=c.ScripturaBDBHptFormat.format(record.html,record);
  assert.ok(!/<a\b[^>]*\shref="\//.test(shown),"rota importada: "+where);
  count.anchors+=refs.length;
  let links=0;
  for(const m of shown.matchAll(/<a\b[^>]*\bhref="#escrituras\/UXLC\/([A-Z0-9]+)\.(\d+)\.(\d+)"[^>]*>/g)){
    links++;count.bible++;assert.ok(verses.has(m[1]+"."+m[2]+"."+m[3]),where+": "+m[1]+"."+m[2]+"."+m[3]);
  }
  for(const m of shown.matchAll(/<a\b[^>]*\bdata-bdbh-lemma="([^"]*)"([^>]*)>/g)){
    links++;count.lexical++;
    assert.ok(headwords.has("BDB"+(/dictionary="aramaico"/.test(m[2])?" Aramaic":"")+", "+m[1]),"remissão sem verbete: "+where+" "+m[1]);
  }
  const n=re=>(shown.match(re)||[]).length;
  const external=n(/data-bdbh-destino="externo"/g),absent=n(/data-bdbh-destino="ausente-uxlc"/g),lxx=n(/href="#apocrifos\/LXX\//g);
  const plain=(destinos[record.ordinal]||[]).filter(r=>r[4]==="falso-link").length;
  count.external+=external;count.absent+=absent;count.apocryphal+=lxx;count.plain+=plain;
  const added=(record.html.match(printed)||[]).length;count.printed+=added;
  assert.equal(links+external+absent+lxx+plain,refs.length+added,"âncora sem classificação: "+where);
}
assert.equal(count.articles,total,name+": artigos traduzidos");
console.log("OK",name,JSON.stringify({rows,...count}));
}
// 5. Casos demonstrados.
const show=(ordinal,ref,label)=>c.ScripturaBDBHptFormat.format('<a data-ref="'+ref+'" href="/x">'+label+'</a>',{ordinal,translation_status:"TRADUCAO_INTEGRAL"});
assert.match(show(0,"Genesis 1:1","Gn 1:1 ff."),/>Gn 1\.1 ss\.<\/a>$/);
assert.match(show(0,"Genesis 1:1","1:1a"),/GEN\.1\.1".*>Gn 1\.1a<\/a>$/);
assert.match(show(1373,"Deuteronomy 5:20","5:25"),/DEU\.5\.23".*>Dt 5\.25<\/a>$/);
assert.match(show(66,"I Samuel 20:18","2 S 20:18"),/2SA\.20\.18".*>2Sm 20\.18<\/a>$/);
assert.match(c.ScripturaBDBHptFormat.format('<a data-bdbh-impresso="1" data-ref="Deuteronomy 5:23" href="/x">Dt 5:20</a>',{ordinal:0,translation_status:"TRADUCAO_INTEGRAL"}),/DEU\.5\.23".*UXLC do Scriptura Lexicon o versículo é.*>Dt 5\.20<\/a>$/);
assert.throws(()=>show(0,"Livro Falso 1:1","1:1"));
// 6. O formatador aceita todas as âncoras da fonte, inclusive dos artigos ainda não traduzidos.
for(const [name,src,,,total] of SECTIONS){
  let tried=0;
  src.forEach((record,i)=>{
    c.ScripturaBDBHptFormat.format([].concat(record.text_html).join(""),{ref:record.source_ref,ordinal:i+1,translation_status:"TRADUCAO_INTEGRAL"});tried++;
  });
  assert.equal(tried,total);
  console.log("OK fonte integral formatável:",name,tried);
}
