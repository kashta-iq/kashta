# 9.4.5 the city islands (one per city, 5 pads) and the 4 new landmarks instead of the religious ones
import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/pend/_pending/mgo2/'; O='/home/claude/kashta/cards/go/'
def fgmask(a,thr=22,gs=150,gd=14):
    bgc=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0)
    near=(np.abs(a-bgc).max(-1)<thr)|((a.max(-1)-a.min(-1)<gd)&(a.min(-1)>gs))
    lb,n=ndi.label(near); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    fg=~np.isin(lb,list(edge)); fg=ndi.binary_opening(fg,np.ones((3,3)))
    lb,n=ndi.label(fg); ar=ndi.sum(fg,lb,range(1,n+1)); fg=np.isin(lb,[i+1 for i,x in enumerate(ar) if x>ar.max()*.02]); fg=ndi.binary_fill_holes(fg)
    return fg
def rgba(src,**kw):
    a=np.asarray(Image.open(P+src).convert('RGB')).astype(int); fg=fgmask(a,**kw)
    al=(ndi.gaussian_filter(fg.astype(float),.8)*255).astype(np.uint8)
    im=Image.fromarray(np.dstack([a,al]).astype(np.uint8),'RGBA'); return im, im.getbbox()
PADS={1:[(508,250,200),(248,425,150),(775,425,150),(365,630,150),(675,625,150)],2:[(512,320,210),(298,450,160),(722,450,160),(395,580,160),(630,580,160)],
 3:[(512,300,200),(265,445,150),(765,445,150),(370,575,150),(660,575,150)],4:[(510,295,200),(270,435,155),(750,415,155),(380,610,155),(705,595,155)],
 5:[(515,330,150),(295,475,160),(750,470,160),(510,690,160),(520,575,120)],6:[(510,280,190),(310,445,160),(705,445,160),(365,560,120),(515,640,140)]}
out=[]
for k in range(1,7):
    im,(x0,y0,x1,y1)=rgba(f'isl{k}.jpg'); pad=10; x0,y0,x1,y1=max(0,x0-pad),max(0,y0-pad),x1+pad,y1+pad
    c=im.crop((x0,y0,x1,y1)); W,H=c.size; s=720/W; c=c.resize((720,round(H*s)),Image.LANCZOS); c.save(O+f'isl{k}.webp',quality=82)
    out.append({'r':round(W/H,3),'s':[[round((x-x0)/W*100,1),round((y-y0)/H*100,1),round(w/W*100*1.25,1)] for x,y,w in PADS[k]]})
for src,nm in [('lm_lake.jpg','c4_1'),('lm_wheel.jpg','c5_4'),('lm_forest.jpg','c6_1'),('lm_library.jpg','c6_5')]:
    im,bb=rgba(src,gs=105,gd=20); c=im.crop(bb); c.thumbnail((300,300),Image.LANCZOS)
    if nm=='c5_4':
        a=np.asarray(c).copy(); h,w=a.shape[:2]; a[int(h*.6):,:int(w*.2),3]=0; c=Image.fromarray(a)
    c.save(O+nm+'.webp',quality=86)
print(json.dumps(out,separators=(',',':')))
