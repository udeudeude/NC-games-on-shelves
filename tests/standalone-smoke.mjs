// Run the generated catalog without network access and exercise buyer interactions.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
const html=fs.readFileSync('dist/NC-Games-On-Shelves-Offline.html','utf8');
const data=JSON.parse(fs.readFileSync('data/catalog.json','utf8'));
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length,1);
assert.match(html,/data-catalog-mode="offline"/);
assert.match(html,/Offline research copy/);
assert.doesNotMatch(html,/fetch\('\.\/data\/catalog\.json'\)/);
const handlers=new Map(), els=new Map();
function el(id){
 if(!els.has(id))els.set(id,{value:({region:'all',age:'all',route:'all',query:''})[id]||'',checked:false,hidden:['shareResult','inquiryResult'].includes(id)});
 const e=els.get(id);
 if(!e.addEventListener)e.addEventListener=(event,fn)=>handlers.set(id+':'+event,fn);
 return e;
}
let fetched=0,printed=0,downloads=0,exported=null;
const anchor={click(){downloads++},remove(){}};
const Url=class extends URL {};
Url.createObjectURL=value=>{exported=value;return 'blob:local'};
Url.revokeObjectURL=()=>{};
const ctx={
 document:{getElementById:el,createElement:tag=>{assert.equal(tag,'a');return anchor},body:{appendChild:x=>assert.equal(x,anchor)}},
 window:{location:{href:'file:///Users/buyer/Downloads/NC-Games-On-Shelves-Offline.html'},addEventListener(){},print(){printed++}},
 URL:Url,Blob,navigator:{},requestAnimationFrame:fn=>fn(),setTimeout:()=>{},
 fetch:()=>{fetched++;throw Error('Offline catalog fetched network data')}
};
vm.runInNewContext(scripts[0][1],ctx,{filename:'offline-catalog.js'});
await new Promise(resolve=>setImmediate(resolve));
assert.equal(fetched,0);
assert.match(el('results').innerHTML,/data-id="sky-5"/);
assert.match(el('count').textContent,new RegExp('of '+data.games.length+' researched editions'));
assert.equal(el('updated').textContent,data.researchedOn);
assert.equal(el('share').disabled,true);
handlers.get('results:click')({target:{closest:()=>({dataset:{select:'tsuro'}})}});
handlers.get('share:click')();
assert.match(el('shelf-message').textContent,/require a hosted catalog/);
assert.equal(el('shareResult').hidden,true);
el('route').value='acd';
handlers.get('route:input')();
assert.doesNotMatch(el('results').innerHTML,/data-id="tsuro"/);
handlers.get('export:click')();
assert.equal(downloads,1);
assert.match(await exported.text(),/Tsuro: The Game of the Path/);
handlers.get('print:click')();
assert.equal(printed,1);
console.log('Offline catalog passed: no fetch, filter, selection, buyer CSV, print and local-path privacy');
