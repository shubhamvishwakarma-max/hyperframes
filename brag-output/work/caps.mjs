import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
const b=await chromium.launch();const pg=await b.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
await pg.goto('file://'+process.cwd()+'/index.html');await pg.evaluate(()=>window.__ready);
console.log((await pg.evaluate(()=>window.__capChunks)).map(c=>c[0].toFixed(2)+'-'+c[1].toFixed(2)+' '+c[2]).join('\n'));console.log(errs.join('\n')||'no errors');await b.close();
