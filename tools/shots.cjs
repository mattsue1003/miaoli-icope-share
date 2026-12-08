const puppeteer=require('/Users/matt/Claude/影片/功能性訓練/node_modules/puppeteer-core');
(async()=>{
const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--hide-scrollbars']});
const p=await b.newPage();await p.setViewport({width:1280,height:800,deviceScaleFactor:1.5});
const shot=(n)=>p.screenshot({path:'img/'+n+'.jpg',type:'jpeg',quality:82});
// QR toolbox
await p.goto('https://mattsue1003.github.io/qr-toolbox/',{waitUntil:'networkidle2'});await shot('qt01_home');
const tiles=await p.$$eval('.tile',e=>e.map(x=>x.innerText.replace(/\n/g,' | ')));console.log(tiles);
await p.evaluate(()=>{[...document.querySelectorAll('.tile')].find(t=>/撥電話/.test(t.innerText)).click()});
await new Promise(r=>setTimeout(r,600));await shot('qt02_tel_empty');
const ins=await p.$$eval('#tool input,#tool textarea',e=>e.map(x=>x.type+':'+(x.placeholder||'')+':'+x.id+':'+x.name));console.log(ins);
const fields=await p.$$('#tool input');
await fields[0].type('長照專線');await fields[1].type('1966');if(fields[2])await fields[2].type('週一到週五 8:30–17:30');
await new Promise(r=>setTimeout(r,500));
const btns=await p.$$eval('#tool button',e=>e.map(x=>x.innerText));console.log(btns);
await p.evaluate(()=>{const b=[...document.querySelectorAll('#tool button')].find(t=>/產生|製作|做/.test(t.innerText));if(b)b.click()});
await new Promise(r=>setTimeout(r,800));await shot('qt03_tel_done');
console.log(await p.evaluate(()=>document.querySelector('#tool').innerText.slice(0,600)));
// MI site
await p.goto('https://mattsue1003.github.io/motivational-interviewing/',{waitUntil:'networkidle2'});await shot('mi01_home');
const heads=await p.$$eval('h2',e=>e.map(x=>x.innerText+'@'+Math.round(x.getBoundingClientRect().top+scrollY)+'#'+(x.closest('section')||{}).id));console.log(heads);
const navs=await p.$$eval('nav a',e=>e.map(x=>x.innerText+'>'+x.getAttribute('href')));console.log(navs);
// leaflets
await p.goto('https://icope-leaflets-tw-2026.tedandet.chatgpt.site/',{waitUntil:'networkidle2',timeout:60000});await shot('lf01_home');
await p.evaluate(()=>{const e=document.querySelector('#library');if(e)e.scrollIntoView()});await new Promise(r=>setTimeout(r,1500));await shot('lf02_library');
const fl=await p.$$eval('button',e=>e.map(x=>x.innerText.replace(/\n/g,' ')).filter(Boolean).slice(0,40));console.log(fl);
await b.close();})().catch(e=>{console.error(e);process.exit(1)});
