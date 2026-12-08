const puppeteer=require('/Users/matt/Claude/影片/功能性訓練/node_modules/puppeteer-core');
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--allow-file-access-from-files']});
const p=await b.newPage();await p.setViewport({width:1280,height:905});
await p.goto('file://'+process.cwd()+'/print.html',{waitUntil:'networkidle0'});
await p.evaluate(()=>document.fonts.ready);await new Promise(r=>setTimeout(r,1500));
console.log(await p.title());
const bad=await p.$$eval('img',e=>e.filter(x=>!x.naturalWidth).map(x=>x.src.split('/').pop()));console.log('broken',bad);
await p.pdf({path:process.argv[2],width:'1280px',height:'905px',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
await b.close()})();
