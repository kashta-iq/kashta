import numpy as np
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/pend/_pending/mgo/'; O='/home/claude/kashta/cards/go/'
def alpha_cut(a, thr):
    bgc=np.median(np.concatenate([a[:6].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0)
    near=np.abs(a-bgc).max(-1)<thr
    lb,n=ndi.label(near); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    fg=~np.isin(lb,list(edge)); fg=ndi.binary_opening(fg,np.ones((3,3))); fg=ndi.binary_fill_holes(fg)
    return fg
def cut(src, names, S, thr=30, ymax=None, minw=60):
    im=Image.open(P+src).convert('RGB'); a=np.asarray(im).astype(int)
    if ymax: a=a[:int(a.shape[0]*ymax)]
    fg=alpha_cut(a,thr)
    # drop small things (text lines, specks)
    lb,n=ndi.label(fg); ar=ndi.sum(fg,lb,range(1,n+1)); fg=np.isin(lb,[i+1 for i,x in enumerate(ar) if x>ar.max()*.06])
    col=fg.sum(0)>2; R=[]; x=0
    while x<len(col):
        if col[x]:
            x0=x
            while x<len(col) and col[x]: x+=1
            if x-x0>minw: R.append((x0,x))
        x+=1
    assert len(R)==len(names),(src,R)
    al=(ndi.gaussian_filter(fg.astype(float),.8)*255).astype(np.uint8)
    rgba=Image.fromarray(np.dstack([a,al]).astype(np.uint8),'RGBA')
    for (x0,x1),nm in zip(R,names):
        pc=rgba.crop((x0,0,x1,a.shape[0])); pc=pc.crop(pc.getbbox()); s=S/max(pc.size); pc=pc.resize((round(pc.width*s),round(pc.height*s)),Image.LANCZOS)
        pc.save(O+nm+'.webp',quality=86)
for c,src,ym in [(1,'c1_baghdad.jpg',.80),(2,'c2_babylon.jpg',None),(3,'c3_basra.jpg',.80),(4,'c4_karbala.jpg',None),(5,'c5_erbil.jpg',None),(6,'c6_mosul.jpg',None)]:
    cut(src,[f'c{c}_{i}' for i in range(1,6)],300,ymax=ym)
cut('icons.jpg',['hammer','shield','shovel','cash','dice','star'],128)
im=Image.open(P+'mascot.jpg').convert('RGB'); a=np.asarray(im).astype(int); fg=alpha_cut(a,30)
lb,n=ndi.label(fg); ar=ndi.sum(fg,lb,range(1,n+1)); fg=np.isin(lb,[np.argmax(ar)+1]); fg=ndi.binary_fill_holes(fg)
r=Image.fromarray(np.dstack([a,(ndi.gaussian_filter(fg.astype(float),.8)*255)]).astype(np.uint8),'RGBA'); r=r.crop(r.getbbox()); r.thumbnail((360,360)); r.save(O+'mascot.webp',quality=86)
Image.open(P+'island.jpg').convert('RGB').resize((540,960),Image.LANCZOS).save(O+'island.webp',quality=76)
print('ok')
