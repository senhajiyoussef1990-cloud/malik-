// node rendu_cours.js cours.html donnees.json tableaux.json images dossier t1 t2… | … debut fin sortie.mp4
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),{pathToFileURL}=require('url')
;(async()=>{const[,,anim,don,tab,a,b,...r]=process.argv,FPS=25,nav=await chromium.launch({args:['--allow-file-access-from-files']}),pg=await nav.newPage({viewport:{width:1920,height:1080}})
let faute;pg.on('pageerror',e=>faute=e);await pg.goto(pathToFileURL(anim).href)
await pg.evaluate(async([d,t])=>{init(d,t);await Promise.all([...document.fonts].map(f=>f.load()))},[JSON.parse(fs.readFileSync(don)),JSON.parse(fs.readFileSync(tab))])
if(a=='images'){const deb=await pg.evaluate(()=>verifier());if(deb.length)console.log('DÉBORDE',deb);for(const t of r){await pg.evaluate(t=>{render(t)},+t);await pg.screenshot({path:`${b}/i${(+t).toFixed(2).padStart(6,'0')}.png`})}}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',''+FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r',''+FPS,r[0]],{stdio:['pipe','inherit','inherit']})
const fini=new Promise((ok,ko)=>ff.on('close',c=>c?ko(Error('ffmpeg '+c)):ok()));let s
for(let i=+a;i<+b;i++){if(await pg.evaluate(t=>render(t),i/FPS)||!s)s=await pg.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(s))await new Promise(k=>ff.stdin.once('drain',k))}
ff.stdin.end();await fini}
await nav.close();if(faute)throw faute})().catch(e=>{console.error(e);process.exit(1)})
