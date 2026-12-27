"""Regression test: plays full games in headless Chrome with the song-preview lookups stubbed out.

Usage (from the repo root):
    pip install playwright && playwright install chromium   # once
    python3 tests/longtest.py comp coop

Expected output, one line per mode:
    R comp turns 45 play failures 0 Audio objects 1 errors []
    R coop turns N  play failures 0 Audio objects 1 errors []
"play failures" must be 0, "Audio objects" must be 1, "errors" must be [].
"""
import os,re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_HTML='/tmp/timeline-hits-test.html'
# expose a few top-level bindings so the test can read them
html=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
html=re.sub(r'^let G\b','var G',html,flags=re.M)
html=re.sub(r'^let player\b','var player',html,flags=re.M)
open(TEST_HTML,'w',encoding='utf-8').write(html)
CHROME='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
from playwright.sync_api import sync_playwright
import urllib.parse,json,io,wave,base64,sys
buf=io.BytesIO();w=wave.open(buf,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(8000);w.writeframes(b'\0\0'*8000*3);w.close()
wav='data:audio/wav;base64,'+base64.b64encode(buf.getvalue()).decode()
def stub(r):
    u=urllib.parse.urlparse(r.request.url);q=urllib.parse.parse_qs(u.query);cb=q['callback'][0]
    t=q.get('term',['x'])[0];res=[{"trackId":int(q.get('id',['1'])[0]),"artistName":t,"trackName":t,"previewUrl":wav}]
    r.fulfill(body=f'{cb}({json.dumps({"results":res})})',content_type='text/javascript')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME,args=['--autoplay-policy=no-user-gesture-required'])
    for mode in sys.argv[1:]:
        pg=b.new_page(viewport={'width':390,'height':800});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script("window.__audios=0;const A=window.Audio;window.Audio=function(...a){window.__audios++;return new A(...a)};window.Audio.prototype=A.prototype;")
        pg.route('**/itunes.apple.com/**',stub);pg.route('**/fonts.*/**',lambda r:r.abort())
        pg.goto('file://'+TEST_HTML+'');pg.wait_for_timeout(300)
        if mode=='coop':pg.click('#mCoop')
        pg.fill('#goal','20');pg.click('#start');pg.wait_for_timeout(200)
        fails=0;turns=0
        for k in range(45):
            if pg.is_visible('#win'):break
            pg.click('#ready');pg.wait_for_timeout(250)
            pg.click('#disc');pg.wait_for_timeout(150)
            if pg.evaluate("player.paused"):fails+=1
            pg.click('#tTl .slot >> nth=0');pg.wait_for_timeout(120)
            if pg.is_visible('#judge'):pg.click('#doReveal')
            pg.wait_for_timeout(150)
            if pg.evaluate("player.paused"):fails+=1000
            turns+=1;pg.click('#next');pg.wait_for_timeout(100)
        print('R',mode,'turns',turns,'play failures',fails,'Audio objects',pg.evaluate('window.__audios'),'errors',errs[:2],flush=True);pg.close()
    b.close()
