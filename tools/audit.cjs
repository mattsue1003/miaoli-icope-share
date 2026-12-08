const puppeteer=require('/Users/matt/Claude/影片/功能性訓練/node_modules/puppeteer-core');
const W=ms=>new Promise(r=>setTimeout(r,ms));const out='/private/tmp/claude-501/s/774663689719/scratchpad/aud/';
require('fs').mkdirSync(out,{recursive:true});
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--hide-scrollbars','--allow-file-access-from-files']});
const p=await b.newPage();await p.setViewport({width:1280,height:779,deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+process.cwd()+'/index.html',{waitUntil:'networkidle2'});await W(1500);
const n=await p.$$eval('.slide',e=>e.length);const only=process.argv.slice(2).map(Number);
for(let i=1;i<=n;i++){ if(only.length&&!only.includes(i))continue;
  await p.evaluate(i=>{location.hash='#s'+i},i);await W(350);
  const r=await p.evaluate(()=>{const s=document.querySelector('.slide.on');const bad=[...s.querySelectorAll('img')].filter(x=>x.complete&&!x.naturalWidth).map(x=>x.src.split('/').pop());
    const kids=[...s.querySelectorAll('.prompt,.steps,.box,.talk,.three>div,.four>*,.flow>div')].filter(e=>e.scrollHeight>e.clientHeight+2).map(e=>e.className+':'+e.scrollHeight+'>'+e.clientHeight);
    return {t:s.dataset.title,sh:s.scrollHeight,ch:s.clientHeight,bad,kids}});
  if(r.sh>r.ch+1||r.bad.length||r.kids.length)console.log(i,JSON.stringify(r));
  await p.screenshot({path:out+String(i).padStart(2,'0')+'.jpg',type:'jpeg',quality:70});}
await b.close()})();
