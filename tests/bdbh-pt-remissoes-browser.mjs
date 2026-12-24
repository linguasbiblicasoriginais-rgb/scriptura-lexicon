/* Playwright: remissões do BDB a outros verbetes abrem o verbete exato, inclusive entre homônimos e no aramaico. */
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {createRequire} from "node:module";
const {chromium}=createRequire(import.meta.url)("playwright");
const base=process.env.AUDIT_URL||"http://127.0.0.1:8765/";
const id=ref=>(ref.startsWith("BDB Aramaic, ")?"entry-bdba-":"entry-bdbh-")+createHash("sha256").update(ref).digest("hex").slice(0,20);
const cases=[
  "BDB, אבה","BDB, אָצֵל²","BDB, אֶפְרָ֫תָה","BDB, גּוּר⁵","BDB Aramaic, ראה"
];
const browser=await chromium.launch({headless:true});
try{
  const page=await browser.newPage({viewport:{width:1200,height:900}});
  const errors=[];page.on("pageerror",e=>errors.push(e.message));
  /* Abre a remissão a partir de um link com o mesmo marcado que o formatador produz. */
  for(const target of cases){
    await page.goto(base+"#hebraico",{waitUntil:"domcontentloaded"});
    await page.waitForFunction(()=>window.ScripturaRunSearch&&document.querySelector("#source-filter option[value=BDB]"),null,{timeout:30000});
    const aramaic=target.startsWith("BDB Aramaic, "),lemma=target.replace(/^BDB(?: Aramaic)?, /,"");
    await page.evaluate(([lemma,aramaic])=>{
      const box=document.createElement("div");box.className="bdbh-pt-section";
      const a=document.createElement("a");a.className="bdbh-pt-xref";a.href="#";a.dataset.bdbhLemma=lemma;
      if(aramaic)a.dataset.bdbhDictionary="aramaico";
      box.append(a);document.body.append(box);a.click();
    },[lemma,aramaic]);
    const card=page.locator("#"+id(target));
    await card.waitFor({state:"visible",timeout:30000});
    console.log("OK",target);
  }
  assert.deepEqual(errors,[]);
}finally{await browser.close();}
