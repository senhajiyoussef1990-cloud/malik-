import base64,sys
from playwright.sync_api import sync_playwright
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
jobs={'EtSi_photo-profil_1080x1080.png':'profil()',
 'EtSi_couverture-Facebook_1640x624.png':'couverture(1640,624,{w:1100,h:560})',
 'EtSi_banniere-YouTube_2560x1440.png':'couverture(2560,1440,{w:1546,h:423})'}
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--allow-file-access-from-files']);pg=b.new_page()
  pg.on('pageerror',lambda e:print('ERR',e));pg.goto('file://'+D+'brand.html');pg.evaluate('window.READY')
  for f,js in jobs.items():
    open(D+f,'wb').write(base64.b64decode(pg.evaluate(js).split(',')[1]));print(f)
  b.close()
