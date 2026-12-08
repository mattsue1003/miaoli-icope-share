const puppeteer=require('/Users/matt/Claude/影片/功能性訓練/node_modules/puppeteer-core');
const W=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--hide-scrollbars']});
const p=await b.newPage();await p.setViewport({width:1280,height:800,deviceScaleFactor:1.5});
const shot=(n)=>p.screenshot({path:'img/'+n+'.jpg',type:'jpeg',quality:82});
await p.goto('https://mattsue1003.github.io/motivational-interviewing/',{waitUntil:'networkidle2'});
for(const [id,n] of [['spirit','mi02_spirit'],['skills','mi03_oars'],['talk','mi04_talk'],['cases','mi05_cases'],['prof','mi06_prof'],['pocket','mi07_pocket']]){
  await p.evaluate(i=>{const e=document.getElementById(i);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-70)},id);await W(700);await shot(n)}
// ruler
await p.evaluate(()=>{const e=[...document.querySelectorAll('h3')].find(h=>/準備度尺規/.test(h.innerText));window.scrollTo(0,e.getBoundingClientRect().top+scrollY-90)});
await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()==='4');if(b)b.click()});await W(600);await shot('mi08_ruler');
// EPE
await p.evaluate(()=>{const e=[...document.querySelectorAll('h3')].find(h=>/先問/.test(h.innerText));window.scrollTo(0,e.getBoundingClientRect().top+scrollY-140)});await W(500);await shot('mi09_epe');
await p.goto('https://icope-leaflets-tw-2026.tedandet.chatgpt.site/',{waitUntil:'networkidle2',timeout:60000});
await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(x=>/^轉介指引/.test(x.innerText));b.click();b.scrollIntoView({block:'start'});window.scrollBy(0,-80)});await W(1500);await shot('lf03_referral');
await p.evaluate(()=>{const b=[...document.querySelectorAll('button')].find(x=>/放大觀看/.test(x.innerText));b.click()});await W(1500);await shot('lf04_zoom');
await p.keyboard.press('Escape');await W(400);
await p.evaluate(()=>{const e=document.querySelector('#resources');if(e)window.scrollTo(0,e.getBoundingClientRect().top+scrollY-70)});await W(1200);await shot('lf05_resources');
await p.evaluate(()=>{const e=document.querySelector('#forms');if(e)window.scrollTo(0,e.getBoundingClientRect().top+scrollY-70)});await W(1200);await shot('lf06_forms');
await p.goto('https://icope-leaflets-tw-2026.tedandet.chatgpt.site/assessment',{waitUntil:'networkidle2',timeout:60000});await W(800);await shot('lf07_assess');
await p.goto('https://mattsue1003.github.io/qr-toolbox/',{waitUntil:'networkidle2'});
await p.evaluate(()=>{[...document.querySelectorAll('.tile')].find(t=>/撥電話/.test(t.innerText)).click()});await W(500);
const f=await p.$$('#tool input');await f[0].type('長照專線');await f[1].type('1966');await f[2].type('週一到週五 8:30–17:30');
await p.evaluate(()=>{[...document.querySelectorAll('#tool button')].find(t=>/產生/.test(t.innerText)).click()});await W(600);
await p.evaluate(()=>{[...document.querySelectorAll('#tool button')].find(t=>/放大給對方掃/.test(t.innerText)).click()});await W(800);await shot('qt04_big');
await b.close();})().catch(e=>{console.error(e);process.exit(1)});
