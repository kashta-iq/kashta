import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
P='/home/claude/pend/_pending/mgo/'; O='/home/claude/kashta/cards/go/'
exec(open('/home/claude/kashta/_tools/go_assets.py').read().split("for c,src,ym in")[0].split("P='/home")[0])
def cutx(src,names,S,thr=30,minw=40,frac=.03):
    im=Image.open(P+src).convert('RGB'); a=np.asarray(im).astype(int)
    bgc=np.median(np.concatenate([a[:6].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0)
    near=np.abs(a-bgc).max(-1)<thr; lb,n=ndi.label(near); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    fg=~np.isin(lb,list(edge)); fg=ndi.binary_opening(fg,np.ones((3,3))); fg=ndi.binary_fill_holes(fg)
    lb,n=ndi.label(fg); ar=ndi.sum(fg,lb,range(1,n+1)); fg=np.isin(lb,[i+1 for i,x in enumerate(ar) if x>ar.max()*frac])
    col=fg.sum(0)>2; R=[]; x=0
    while x<len(col):
        if col[x]:
            x0=x
            while x<len(col) and col[x]: x+=1
            if x-x0>minw: R.append((x0,x))
        x+=1
    assert len(R)==len(names),(src,R)
    al=(ndi.gaussian_filter(fg.astype(float),.8)*255).astype(np.uint8); rgba=Image.fromarray(np.dstack([a,al]).astype(np.uint8),'RGBA')
    for (x0,x1),nm in zip(R,names):
        pc=rgba.crop((x0,0,x1,a.shape[0])); pc=pc.crop(pc.getbbox()); s=S/max(pc.size); pc=pc.resize((round(pc.width*s),round(pc.height*s)),Image.LANCZOS); pc.save(O+nm+'.webp',quality=86)
cutx('ui_toolbar.jpg',['tb_friends','tb_album','tb_roll','tb_build','tb_tasks'],160)
cutx('ui_decor.jpg',['d_palm','d_tree','d_taxi','d_bus','d_house','d_lamp','d_bush','d_fountain'],180,thr=26,minw=30)
cutx('frames.jpg',['fr1','fr2','fr3','fr4','fr5'],300,thr=26)
cutx('packs.jpg',['pk_g','pk_o','pk_p','pk_b'],260,thr=26)
for n,w,h in [('bg_friends',540,960),('bg_album',540,960),('bg_build',540,960),('bg_tasks',540,960)]:
    Image.open(P+n+'.jpg').convert('RGB').resize((w,h),Image.LANCZOS).save(O+n+'.webp',quality=74)
im=Image.open(P+'bg_event_flags.jpg').convert('RGB'); W,H=im.size; im.crop((int(W*.40),0,int(W*.60),H)).resize((330,700),Image.LANCZOS).save(O+'bg_event.webp',quality=76)
print('ok')
