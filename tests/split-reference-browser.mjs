/* Playwright: referências do BDB abrem em tela dividida, sem tirar o verbete do ponto de leitura. */
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {createRequire} from "node:module";
const {chromium}=createRequire(import.meta.url)("playwright");
const base=process.env.AUDIT_URL||"http://127.0.0.1:8765/";
const shots=process.env.SHOTS;
const id=ref=>(ref.startsWith("BDB Aramaic, ")?"entry-bdba-":"entry-bdbh-")+createHash("sha256").update(ref).digest("hex").slice(0,20);
const browser=await chromium.launch({headless:true});

async function openEntry(page,ref){
  const aramaic=ref.startsWith("BDB Aramaic, ");
  await page.goto(base+(aramaic?"#aramaico":"#hebraico"),{waitUntil:"domcontentloaded"});
  await page.waitForFunction(s=>window.ScripturaOpenBdbEntry&&document.querySelector("#source-filter option[value="+s+"]"),aramaic?"BDBA":"BDB",{timeout:30000});
  await page.evaluate(([l,a])=>window.ScripturaOpenBdbEntry(l,a),[ref.replace(/^BDB(?: Aramaic)?, /,""),aramaic]);
  const card=page.locator("#"+id(ref));
  await card.waitFor({state:"visible",timeout:30000});
  await page.waitForTimeout(900); // fim da rolagem suave da abertura
  return card;
}
const pane=page=>page.frameLocator("#split-pane iframe");
const settled=page=>page.waitForFunction(()=>{const p=document.querySelector("#split-pane");return p&&!p.classList.contains("is-pending");},null,{timeout:30000});
const top=locator=>locator.evaluate(node=>node.getBoundingClientRect().top);
const isSplit=page=>page.evaluate(()=>document.documentElement.classList.contains("scriptura-dividida"));
/* Leva o link ao meio da tela, como numa leitura já adiantada. */
async function reach(link){
  await link.evaluate(node=>node.scrollIntoView({block:"center",behavior:"instant"}));
}
async function run(name,viewport,options,body){
  const context=await browser.newContext({viewport,...options}),page=await context.newPage(),errors=[];
  page.on("pageerror",e=>errors.push(e.message));
  await body(page);
  assert.deepEqual(errors,[],name);
  console.log("OK",name);
  await context.close();
}
const wide={width:1366,height:768};
const cases=[
 ["computador: Bíblia, remissão, voltar e fechar",wide,{},async page=>{
  const card=await openEntry(page,"BDB, בַּ֫יִת");
  const link=card.locator('a.bdbh-pt-bible-link').nth(60);
  await reach(link);
  const url=page.url(),before=await top(link),hash=await link.getAttribute("href");
  await link.click();await settled(page);
  assert.ok(Math.abs(await top(link)-before)<3,"o link mudou de altura");
  assert.equal(page.url(),url,"o endereço do verbete mudou");
  assert.ok(await card.isVisible());
  const boxes=await page.evaluate(()=>[document.body.getBoundingClientRect(),document.querySelector("#split-pane").getBoundingClientRect()].map(b=>[b.left,b.right]));
  assert.deepEqual(boxes,[[0,683],[683,1366]]);
  assert.ok(await page.evaluate(()=>document.body.scrollWidth<=document.body.clientWidth),"rolagem horizontal");
  const verse=pane(page).locator(".scripture-verse-selected");
  assert.equal(await verse.getAttribute("data-scripture-verse"),hash.split(".").pop());
  const inside=await verse.evaluate(n=>{const b=n.getBoundingClientRect();return b.bottom>0&&b.top<innerHeight;});
  assert.ok(inside,"versículo fora da vista");
  if(shots)await page.screenshot({path:shots+"/biblia.png"});
  // segunda referência: remissão ao próprio BDB, no mesmo painel
  const xref=card.locator("a.bdbh-pt-xref").first();
  const target=await xref.evaluate(n=>"BDB"+(n.dataset.bdbhDictionary==="aramaico"?" Aramaic":"")+", "+n.dataset.bdbhLemma); // destino verificado, que pode diferir do data-ref da fonte
  await reach(xref);const at=await top(xref);
  await xref.click();await settled(page);
  assert.ok(Math.abs(await top(xref)-at)<3);
  await pane(page).locator("#"+id(target)).waitFor({state:"visible"});
  assert.equal(await page.locator("#split-pane iframe").count(),1);
  assert.ok(await page.locator(".split-pane-back").isDisabled());
  if(shots)await page.screenshot({path:shots+"/remissao.png"});
  // referência clicada dentro do painel fica no painel, e o voltar a desfaz
  const inner=pane(page).locator("#"+id(target)+" a[href]").first();
  await inner.click();await settled(page);
  assert.equal(await pane(page).locator("#split-pane").count(),0,"painel dentro do painel");
  await page.locator(".split-pane-back").click();await settled(page);
  await pane(page).locator("#"+id(target)).waitFor({state:"visible"});
  // o leitor continua a leitura e fecha: o texto fica onde estava
  await page.evaluate(()=>document.body.scrollBy({top:700,behavior:"instant"}));
  const reading=()=>page.evaluate(()=>{
    window.__mark??=(()=>{const c=document.caretRangeFromPoint(document.body.clientWidth/2,innerHeight*.25);return [c.startContainer,Math.min(c.startOffset,c.startContainer.length-1)];})();
    const r=document.createRange();r.setStart(...window.__mark);r.setEnd(window.__mark[0],window.__mark[1]+1);return r.getBoundingClientRect().top;});
  const mark=await reading();
  await page.locator(".split-pane-close").click();
  assert.equal(await isSplit(page),false);
  assert.ok(Math.abs(await reading()-mark)<3,"o ponto de leitura mudou ao fechar");
 }],
 ["teclado, Esc e tema",wide,{},async page=>{
  const card=await openEntry(page,"BDB, אָב");
  const link=card.locator("a.bdbh-pt-xref").first();
  await link.focus();await page.keyboard.press("Enter");await settled(page);
  assert.ok(await page.locator(".split-pane-close").evaluate(n=>n===document.activeElement));
  await page.evaluate(()=>applyTheme("light",false));
  await page.waitForFunction(()=>document.querySelector("#split-pane iframe").contentDocument.documentElement.dataset.theme==="light");
  await page.keyboard.press("Escape");
  assert.equal(await isSplit(page),false);
  assert.ok(await card.isVisible());
  assert.ok(await link.evaluate(n=>n===document.activeElement));
  // Esc com o foco dentro do painel também fecha
  await link.click();await settled(page);
  await pane(page).locator("body").press("Escape");
  await page.waitForFunction(()=>!document.documentElement.classList.contains("scriptura-dividida"));
  // sair do dicionário desfaz a divisão
  await link.click();await settled(page);
  await page.locator("#home-button").click();
  assert.equal(await isSplit(page),false);
 }],
 ["artigo aramaico com links crus da fonte",wide,{},async page=>{
  const card=await openEntry(page,"BDB Aramaic, אֲבַד");
  const bible=card.locator('a[data-ref^="Daniel "]').first();
  await bible.click();await settled(page);
  const [chapter,verse]=(await bible.getAttribute("data-ref")).split(" ")[1].split(":");
  assert.ok((await pane(page).locator("body").evaluate(()=>location.hash)).endsWith("/DAN."+chapter+"."+verse));
  assert.match(new URL(page.url()).hash,/^#aramaico$/);
  const xref=card.locator('a[data-ref^="BDB"]').first();
  if(await xref.count()){
   await xref.click();await settled(page);
   await pane(page).locator("#"+id(await xref.getAttribute("data-ref"))).waitFor({state:"visible"});
  }
 }],
 ["celular: verbete em cima, referência embaixo",{width:390,height:844},{hasTouch:true,isMobile:true},async page=>{
  const card=await openEntry(page,"BDB, בַּ֫יִת");
  const link=card.locator("a.bdbh-pt-bible-link").nth(60);
  await link.evaluate(node=>node.scrollIntoView({block:"end",behavior:"instant"}));
  await link.tap();await settled(page);
  const box=await link.evaluate(n=>{const b=n.getBoundingClientRect();return [b.top,b.bottom];});
  assert.ok(box[0]>=0&&box[1]<=422,"link coberto pelo painel: "+box);
  assert.ok(await pane(page).locator(".scripture-verse-selected").isVisible());
  assert.ok(await page.evaluate(()=>document.body.scrollWidth<=document.body.clientWidth),"rolagem horizontal");
  if(shots)await page.screenshot({path:shots+"/celular.png"});
 }]
];
try{
  const results=await Promise.allSettled(cases.map(c=>run(...c)));
  const failures=results.flatMap((r,i)=>r.status==="rejected"?[cases[i][0]+": "+r.reason.stack]:[]);
  if(failures.length)throw Error(failures.join("\n\n"));
}finally{await browser.close();}
