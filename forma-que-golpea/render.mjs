// node render.mjs fotos index.html panel.jpg 0.5 1 2 ...      varios cuadros en un panel
// node render.mjs foto index.html cuadro.png 3.2              un cuadro a tamano completo
// node render.mjs video index.html final.mp4 0 16 [sonido.wav]
// Necesita Node, ffmpeg, Google Chrome y: npm install three playwright-core
import {chromium} from 'playwright-core'; import {spawn,execFileSync} from 'node:child_process'; import path from 'node:path'; import fs from 'node:fs'; import {pathToFileURL} from 'node:url';
const [,,modo,html,out,...r]=process.argv, exe=[process.env.CHROME||'',(process.env.LOCALAPPDATA||'')+'/Google/Chrome/Application/chrome.exe','/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/usr/bin/google-chrome','C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Google/Chrome/Application/chrome.exe'].find(f=>fs.existsSync(f));
if(!exe){console.log('No encuentro Google Chrome. Define la variable CHROME con su ruta.');process.exit(1)}
const b=await chromium.launch({executablePath:exe,headless:true,args:['--allow-file-access-from-files']});
const nueva=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERROR',e.message));p.on('console',m=>m.type()==='error'&&console.log('CONSOLE',m.text()));await p.goto(pathToFileURL(path.resolve(html)).href+'?render=1');await p.waitForFunction(()=>typeof window.draw==='function'&&(window.listo===undefined||window.listo===true),null,{timeout:60000});return p};
const cap=(p,t,png)=>p.evaluate(([t,png])=>{window.draw(t);const c=document.querySelector('canvas');return c.toDataURL(png?'image/png':'image/jpeg',.95).split(',')[1]},[t,png]).then(s=>Buffer.from(s,'base64'));
const ff=(a,i)=>execFileSync('ffmpeg',['-v','error','-y',...a],{input:i,maxBuffer:1<<30});
if(modo==='foto'){const p=await nueva();fs.writeFileSync(out,await cap(p,+r[0],out.endsWith('png')))}
else if(modo==='fotos'){const p=await nueva(),d=fs.mkdtempSync(path.join(path.dirname(path.resolve(out)),'.t'));for(let i=0;i<r.length;i++)fs.writeFileSync(`${d}/${String(i).padStart(3,'0')}.jpg`,await cap(p,+r[i]));const c=Math.min(6,r.length);ff(['-i',`${d}/%03d.jpg`,'-vf',`scale=360:-1,tile=${c}x${Math.ceil(r.length/c)}`,'-frames:v','1',out]);fs.rmSync(d,{recursive:true})}
else{const a=+r[0],z=+r[1],n=Math.round((z-a)*30),N=3,P=await Promise.all(Array.from({length:N},nueva)),buf=new Map();let sig=0,k=0;
 const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-',...(r[2]?['-ss',String(a),'-t',String(z-a),'-i',r[2],'-c:a','aac','-b:a','192k']:[]),'-c:v','libx264','-preset','veryfast','-crf','15','-vf','scale=in_range=full:out_range=tv,format=yuv420p',out],{stdio:['pipe','inherit','inherit']});
 const saca=async()=>{while(buf.has(k)){const x=buf.get(k);buf.delete(k);k++;if(!f.stdin.write(x))await new Promise(q=>f.stdin.once('drain',q))}};let cola=Promise.resolve();
 await Promise.all(P.map(async p=>{while(sig<n){const i=sig++;buf.set(i,await cap(p,a+i/30));cola=cola.then(saca);while(buf.size>60)await new Promise(q=>setTimeout(q,20))}}));await cola;await saca();f.stdin.end();await new Promise(q=>f.on('close',q));console.log(n,'cuadros ->',out)}
await b.close();
