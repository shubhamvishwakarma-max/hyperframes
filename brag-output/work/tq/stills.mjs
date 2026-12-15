import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const times=process.argv.slice(2).map(Number);const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1920,height:1080}});
const errs=[];pg.on('pageerror',e=>errs.push(e.message));pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await pg.goto('file://'+process.cwd()+'/index.html');await pg.evaluate(()=>window.__ready);
for(const t of times){await pg.evaluate(t=>window.render(t),t);await pg.screenshot({path:`stills/s${t.toFixed(2)}.jpg`,type:'jpeg',quality:80})}
console.log(errs.join('\n')||'no errors');await b.close();
