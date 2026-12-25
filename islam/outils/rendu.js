// Images de l'animation. node rendu.js anim.html donnees.json debut fin sortie.mp4 | node rendu.js anim.html donnees.json images dossier t1 t2…
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),{pathToFileURL}=require('url')
;(async()=>{const[,,anim,don,a,b,...r]=process.argv,nav=await chromium.launch({args:['--allow-file-access-from-files']}),pg=await nav.newPage({viewport:{width:1080,height:1920}})
let faute;pg.on('pageerror',e=>faute=e);await pg.goto(pathToFileURL(anim).href)
await pg.evaluate(d=>{init(d);return Promise.all([document.fonts.load('600 20px F','a'),document.fonts.load('700 20px F','a'),document.fonts.load('700 20px A','س')])},JSON.parse(fs.readFileSync(don)))
if(a=='images'){for(const t of r){await pg.evaluate(t=>render(t),+t);await pg.screenshot({path:`${b}/i${(+t).toFixed(2).padStart(6,'0')}.png`})}}
else{const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',r[0]],{stdio:['pipe','inherit','inherit']})
const fini=new Promise((ok,ko)=>ff.on('close',c=>c?ko(Error('ffmpeg '+c)):ok()))
for(let i=+a;i<+b;i++){await pg.evaluate(t=>render(t),i/30);const s=await pg.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(s))await new Promise(k=>ff.stdin.once('drain',k))}
ff.stdin.end();await fini}
await nav.close();if(faute)throw faute})().catch(e=>{console.error(e);process.exit(1)})
