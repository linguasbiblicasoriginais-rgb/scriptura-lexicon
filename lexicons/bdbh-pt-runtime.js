"use strict";
/* BDB-H/PT: remissões lexicais internas (sem URLs relativos da Sefaria).
 * O identificador do cartão deriva da referência da fonte ("BDB, lema" com o índice do homônimo),
 * de modo que a remissão abre o verbete exato, e não apenas a lista de homógrafos. */
(function(){
  const WAIT=15000;
  let request=0;
  async function targetId(raw,aramaic){
    if(!window.crypto?.subtle)return null;
    const bytes=new TextEncoder().encode((aramaic?"BDB Aramaic, ":"BDB, ")+raw);
    const digest=new Uint8Array(await window.crypto.subtle.digest("SHA-256",bytes));
    return (aramaic?"entry-bdba-":"entry-bdbh-")
      +Array.from(digest,b=>b.toString(16).padStart(2,"0")).join("").slice(0,20);
  }
  function waitFor(find,current){
    return new Promise(resolve=>{
      const limit=Date.now()+WAIT;
      (function poll(){
        const found=current()?find():null;
        if(found||!current()||Date.now()>limit)resolve(found);
        else window.setTimeout(poll,60);
      })();
    });
  }
  /* Abre a linha do verbete exato e devolve true; sem ela, a lista de resultados do lema continua visível. */
  async function openExact(raw,aramaic,current){
    const id=await targetId(raw,aramaic);
    if(!id||!current())return;
    const body=document.getElementById("search-results"),pages=document.getElementById("search-pagination");
    if(!body)return;
    const row=()=>body.querySelector('.search-row[data-target="'+id+'"]');
    for(let page=1;page<=20&&current();page++){
      await waitFor(()=>row()||(body.querySelector(".search-row")
        &&(page===1||pages?.querySelector('[aria-current="page"]')?.dataset.page===String(page))),current);
      if(!current())return;
      if(row()){row().click();return true;}
      const next=pages?.hidden?null:pages?.querySelector('button[data-page="'+(page+1)+'"]:not([disabled])');
      if(!next)return;
      next.click();
    }
  }
  /* Pesquisa o lema no BDB e abre o verbete exato. Também usada pelo painel da tela dividida. */
  async function openReference(raw,aramaic){
    const lemma=raw.replace(/[¹²³⁴⁵⁶⁷⁸⁹⁰]/gu,"").trim();
    const input=document.getElementById("search-input");
    const source=document.getElementById("source-filter");
    if(!lemma||!input||!source||!window.ScripturaRunSearch) return;
    const dictionary=aramaic?"aramaico":"hebraico";
    const sourceId=aramaic?"BDBA":"BDB";
    if(window.ScripturaGetActiveDictionary?.()!==dictionary){
      document.querySelector('[data-dictionary-target="'+dictionary+'"]')?.click();
    }
    if(Array.from(source.options).some(option=>option.value===sourceId)&&source.value!==sourceId){
      source.value=sourceId;
      source.dispatchEvent(new Event("change",{bubbles:true}));
    }
    input.value=lemma;
    window.ScripturaRunSearch();
    document.getElementById("search-table-wrapper")?.scrollIntoView({block:"start",behavior:"smooth"});
    const ticket=++request;
    const current=()=>ticket===request&&input.value===lemma;
    return openExact(raw,aramaic,current);
  }
  window.ScripturaOpenBdbEntry=openReference;
  document.addEventListener("click",function(event){
    const target=event.target instanceof Element
      ? event.target.closest(".bdbh-pt-section a.bdbh-pt-xref[data-bdbh-lemma]")
      : null;
    if(!target) return;
    event.preventDefault();
    openReference(target.dataset.bdbhLemma||"",target.dataset.bdbhDictionary==="aramaico")
      .catch(error=>console.error("BDB-H/PT: remissão não aberta",error));
  });
})();
