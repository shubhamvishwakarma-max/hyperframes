import { createRequire } from 'module'; import { spawn } from 'child_process';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'fs'; const FPS=30, TJ=JSON.parse(fs.readFileSync('timing.json')), DUR=(TJ.NB||TJ.B).at(-1)+(TJ.I||0), N=Math.round(FPS*DUR), W=4;
const b = await chromium.launch();
const per=Math.ceil(N/W);
await Promise.all(Array.from({length:W},async(_,w)=>{
  const pg=await b.newPage({viewport:{width:1920,height:1080}});
  await pg.goto('file://'+process.cwd()+'/index.html'); await pg.evaluate(()=>window.__ready);
  const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',`seg${w}.mp4`],{stdio:['pipe','inherit','inherit']});
  for(let f=w*per;f<Math.min(N,(w+1)*per);f++){await pg.evaluate(t=>window.render(t),f/FPS);
    const buf=await pg.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
    if(f%300===0)console.log('frame',f);}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));
}));
await b.close();
