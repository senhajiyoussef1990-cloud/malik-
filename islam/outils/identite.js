// logo et couverture de la chaîne -> islam/chaine/*.png. Texte de la couverture dans la zone sûre de YouTube (1546 x 423, au centre).
const {chromium}=require('playwright'),D=require('path').resolve(__dirname,'../chaine')
;(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2560,height:1440}});await p.goto('file://'+D+'/identite.html')
await p.evaluate(()=>logo());await p.waitForTimeout(200);await p.screenshot({path:D+'/Logo.png',clip:{x:0,y:0,width:800,height:800}})
await p.evaluate(()=>banniere());await p.waitForTimeout(200);await p.screenshot({path:D+'/Couverture.png'});await b.close()})()
