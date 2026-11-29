import sys; sys.path.insert(0,'/home/claude/kashta/_tools')
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
P='/home/claude/pend/_pending/monopoly/'; O='/home/claude/kashta/cards/mo/'
def alpha_cut(im, thr=28):
    a=np.asarray(im.convert('RGB')).astype(int)
    bgc=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0)
    near=np.abs(a-bgc).max(-1)<thr
    lb,n=ndi.label(near); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    fg=~np.isin(lb,list(edge)); fg=ndi.binary_opening(fg,np.ones((3,3))); fg=ndi.binary_fill_holes(fg)
    al=ndi.gaussian_filter(fg.astype(float),0.8)
    return Image.fromarray(np.dstack([a,(np.clip(al,0,1)*255)]).astype(np.uint8),'RGBA'), fg
def runs(fg, minw=30):
    col=fg.sum(0)>2; r=[]; x=0
    while x<len(col):
        if col[x]:
            x0=x
            while x<len(col) and col[x]: x+=1
            if x-x0>minw: r.append((x0,x))
        x+=1
    return r
def fit(im,S,pad=4):
    im=im.crop(im.getbbox()); s=(S-2*pad)/max(im.size); im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
    cv=Image.new('RGBA',(S,S),(0,0,0,0)); cv.alpha_composite(im,((S-im.width)//2,(S-im.height)//2)); return cv
def sheet(src,names,S,thr=28,keepshape=False,shadow_cut=False):
    im=Image.open(P+src).convert('RGB'); rg,fg=alpha_cut(im,thr); R=runs(fg); assert len(R)==len(names),(src,R)
    for (x0,x1),n in zip(R,names):
        pc=rg.crop((x0,0,x1,im.height))
        if keepshape:
            pc=pc.crop(pc.getbbox()); s=S/max(pc.size); pc=pc.resize((round(pc.width*s),round(pc.height*s)),Image.LANCZOS); pc.save(O+n+'.webp',quality=88)
        else: fit(pc,S).save(O+n+'.webp',quality=88)
sheet('tokens.jpg',['t1','t2','t3','t4','t5','t6'],128,thr=70)
sheet('house_hotel.jpg',['house','hotel'],96,thr=60)
sheet('icons6.jpg',['i_train','i_power','i_water','i_tax','i_lux','i_chance'],128,thr=30)
sheet('card_backs.jpg',['back_luck','back_tribe'],300,thr=30,keepshape=True)
sheet('corners.jpg',['c_go','c_jail','c_rest','c_tojail'],220,thr=30)
# the frame (photographed on a wall): the red square only
im=Image.open(P+'frame.jpg').convert('RGB'); im.crop((58,58,966,966)).resize((900,900),Image.LANCZOS).save(O+'frame.webp',quality=82)
im=Image.open(P+'deed.jpg').convert('RGB'); a=np.asarray(im).astype(int); m=ndi.binary_opening((a.max(-1)-a.min(-1))>14,np.ones((9,9))); ys,xs=np.where(m)
c=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)).convert('RGBA'); W,H=c.size; mk=Image.new('L',(W,H),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,W-1,H-1),radius=int(W*.04),fill=255); c.putalpha(mk); c.thumbnail((600,600)); c.save(O+'deed.webp',quality=86)
im=Image.open(P+'icon.jpg').convert('RGB'); W=im.width; m=int(W*.12); im.crop((m,m,W-m,W-m)).resize((192,192),Image.LANCZOS).save(O+'ic.webp',quality=82)
Image.open(P+'center_baghdad.jpg').convert('RGB').resize((720,720),Image.LANCZOS).save(O+'win.webp',quality=78)
print('ok')
