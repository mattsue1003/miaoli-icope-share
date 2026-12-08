const puppeteer=require('/Users/matt/Claude/影片/功能性訓練/node_modules/puppeteer-core');
const W=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--hide-scrollbars']});
const p=await b.newPage();await p.setViewport({width:1280,height:800,deviceScaleFactor:1.5});
const shot=(n)=>p.screenshot({path:'img/'+n+'.jpg',type:'jpeg',quality:82});
await p.goto('https://mattsue1003.github.io/qr-toolbox/',{waitUntil:'networkidle2'});
await p.evaluate(()=>{[...document.querySelectorAll('.tile')].find(t=>/通訊錄/.test(t.innerText)).click()});await W(600);
console.log(await p.$$eval('#fields label, #fields input, #fields textarea',e=>e.map(x=>x.tagName+':'+(x.innerText||x.placeholder||'').slice(0,30)+':'+(x.id||'')).join('\n')));
await shot('qt05_card_empty');
const vals=JSON.parse(process.argv[2]||'{}');
for(const [id,v] of Object.entries(vals)){const el=await p.$('#'+id);if(el){await el.type(v)}else console.log('missing',id)}
await W(300);await p.evaluate(()=>document.querySelector('#f button[type=submit]').click());await W(900);
await shot('qt06_card_done');
console.log(await p.evaluate(()=>document.querySelector('#out').innerText.slice(0,300)+'\nERR:'+document.querySelector('#err').innerText));
await b.close();})().catch(e=>{console.error(e);process.exit(1)});
