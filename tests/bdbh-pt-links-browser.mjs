/* Playwright: abre artigos do BDB em português e segue links bíblicos corrigidos até o versículo do UXLC,
   no painel direito da tela dividida. */
import assert from "node:assert/strict";
import {createRequire} from "node:module";
const {chromium}=createRequire(import.meta.url)("playwright");
const base=process.env.AUDIT_URL||"http://127.0.0.1:8765/";
const browser=await chromium.launch({headless:true});
const cases=[
  // lema, destino esperado, texto visível, palavra (consoantes) presente no versículo
  ["בָּעַר","DEU.5.23","Dt 5.25","בער"],
  ["אָבֵל בֵּית מַעֲכָה","2SA.20.18","2Sm 20.18","אבל"],
  ["גְּבוּל","NUM.34.3","Nm 34","גבול"]
];
try{
  for(const [lemma,target,visible,word] of cases){
    const page=await browser.newPage({viewport:{width:1200,height:900}});
    const errors=[];page.on("pageerror",e=>errors.push(e.message));
    await page.goto(base+"#hebraico",{waitUntil:"domcontentloaded"});
    await page.waitForFunction(()=>window.ScripturaRunSearch&&document.querySelector("#source-filter option[value=BDB]"),null,{timeout:30000});
    await page.evaluate(query=>{
      const source=document.getElementById("source-filter"),input=document.getElementById("search-input");
      source.value="BDB";source.dispatchEvent(new Event("change",{bubbles:true}));
      input.value=query;window.ScripturaRunSearch();
    },lemma.replace(/[¹²³]/g,""));
    const link=page.locator('.bdbh-pt-section a[href="#escrituras/UXLC/'+target+'"]',{hasText:visible}).first();
    let found=false;
    await page.locator("tr.search-row").first().waitFor({timeout:30000});
    const rows=page.locator("tr.search-row:visible");
    for(let i=0;i<Math.min(await rows.count(),60)&&!found;i++){
      await rows.nth(i).click();await page.waitForTimeout(250);
      found=await link.count()>0&&await link.isVisible();
    }
    assert.ok(found,lemma+": link "+target+" não encontrado");
    await link.click();
    const pane=page.frameLocator("#split-pane iframe");
    await pane.locator("#scripture-text .scripture-verse-line").first().waitFor({timeout:20000});
    assert.equal(await pane.locator("body").evaluate(()=>location.hash),"#escrituras/UXLC/"+target);
    const [,,verse]=target.split(".");
    const text=await pane.locator("#scripture-text .scripture-verse-line").nth(Number(verse)-1).innerText();
    assert.ok(text.replace(/[^\u05d0-\u05ea]/g,"").includes(word),target+": "+text);
    assert.deepEqual(errors,[]);
    console.log("OK",lemma,visible,"→",target);
    await page.close();
  }
}finally{await browser.close();}
