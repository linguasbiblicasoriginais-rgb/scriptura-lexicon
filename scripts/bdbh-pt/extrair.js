"use strict";
/* BDB-H/PT: extrai fonte, traduções, tabela de destinos e UXLC para JSON de trabalho.
 * Uso (raiz do repositório): node scripts/bdbh-pt/extrair.js <pasta-de-trabalho> */
const fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const out=process.argv[2];if(!out)throw Error("informe a pasta de trabalho");
fs.mkdirSync(out,{recursive:true});
const run=files=>{const c=vm.createContext({console,document:{addEventListener(){}}});c.window=c;
  for(const f of files)vm.runInContext(fs.readFileSync(f,"utf8"),c,{filename:f});return c;};
const aram=process.argv[3]==="bdba"; // seção aramaica (BDB-A)
const manifest=JSON.parse(fs.readFileSync("lexicon-modules.json","utf8")).filter(f=>/lexicons\/bdb[ah]-/.test(f));
const c=run(manifest),fonte=[],pt={};
const lemas=[];
for(const [k,m] of Object.entries(c.ScripturaLexicons))for(const r of m.sourceRecords){
  lemas.push(r.source_ref);if(k.startsWith("bdba-")!==aram)continue;
  fonte.push({ref:r.source_ref,headword:r.headword,html:[].concat(r.text_html).join("")});
}
for(const b of Object.values((aram?c.ScripturaBDBApt:c.ScripturaBDBHpt)||{}))for(const r of b.records)pt[r.ordinal]=r;
// Traduções ainda não revistas (fora do site): entram no trabalho com translation_status RASCUNHO.
const ras="auditoria/"+(aram?"bdba":"bdbh")+"-pt/rascunhos";
if(fs.existsSync(ras))for(const f of fs.readdirSync(ras))for(const r of JSON.parse(fs.readFileSync(path.join(ras,f),"utf8")))pt[r.ordinal]=r;
const u=run(fs.readdirSync("scriptures/texts").filter(f=>/^uxlc-/.test(f)).map(f=>"scriptures/texts/"+f));
fs.writeFileSync(path.join(out,"dados.json"),JSON.stringify({fonte,pt,lemas,destinos:aram?c.ScripturaBDBAptDestinos||{}:c.ScripturaBDBHptDestinos,
  livros:c.ScripturaBDBHptFormat.bookEntries,uxlc:u.ScripturaScriptureTexts.UXLC}));
console.log("fonte",fonte.length,"pt",Object.keys(pt).length);
