# the Claude-artifact copy is at its file limit: every newer picture/sound goes inside one pack file (stkpack.js)
import base64,json,glob,os
R='/home/claude/kashta/'
def du(p,mt): return 'data:%s;base64,'%mt+base64.b64encode(open(R+p,'rb').read()).decode()
img={'stk_enlast':du('cards/emo/enlast.jpg','image/jpeg'),'stk_hakam':du('cards/emo/hakam.png','image/png')}
for i in range(1,12):
    img['stka_ks%d'%i]=du('cards/emo/ks%d.webp'%i,'image/webp'); img['stk_ks%d_p'%i]=du('cards/emo/ks%d_p.png'%i,'image/png')
for d,pre in [('lp','lp_'),('lb','lb_'),('ar','ar_'),('mo','mo_'),('go','go_')]:
    for f in sorted(glob.glob(R+f'cards/{d}/*.webp')):
        b=os.path.basename(f)[:-5]; img[pre+b]=du(f'cards/{d}/{b}.webp','image/webp')
snd={('stk%d'%n):du('sfx/stk%d.mp3'%n,'audio/mpeg') for n in [20,100]+list(range(102,115))}
os.makedirs('/home/claude/artpub',exist_ok=True)
open('/home/claude/artpub/stkpack.js','w').write('window.NGIMG=window.NGIMG||{};Object.assign(window.NGIMG,%s);window.__SFXIN=Object.assign(window.__SFXIN||{},%s);'%(json.dumps(img),json.dumps(snd)))
s=open(R+'index.html').read(); a='<script>window.__SFXIN='; i=s.index(a); j=s.index('</script>',i)+9
open('/home/claude/artpub/index.html','w').write(s[:j]+'\n<script src="stkpack.js"></script>'+s[j:])
print(len(img), os.path.getsize('/home/claude/artpub/stkpack.js')//1024,'KB')
