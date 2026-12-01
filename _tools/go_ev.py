# 9.4.14 event page title + scene, prize-wheel frame (Gemini)
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/pend/_pending/mgo3/'; O='/home/claude/kashta/cards/go/'
def cut(a, seeds_extra=()):
    bg=np.median(np.concatenate([a[:5].reshape(-1,3),a[-5:].reshape(-1,3)]),0)
    near=(np.abs(a-bg).max(-1)<26)|((a.max(-1)-a.min(-1)<16)&(a.min(-1)>200))
    lb,n=ndi.label(near); keep=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    for (y,x) in seeds_extra:
        if lb[y,x]: keep.add(lb[y,x])
    m=np.isin(lb,list(keep)); al=(255*(1-ndi.gaussian_filter(m.astype(float),.8))).astype(np.uint8)
    im=Image.fromarray(np.dstack([a,al]).astype(np.uint8),'RGBA'); return im.crop(im.getbbox())
a=np.asarray(Image.open(P+'ev_title.jpg').convert('RGB')).astype(int); t=cut(a); t.thumbnail((700,700),Image.LANCZOS); t.save(O+'ev_title.webp',quality=88)
sc=Image.open(P+'ev_scene.jpg').convert('RGB'); W,H=sc.size; sc=sc.crop((0,int(H*.42),W,H)); sc.thumbnail((900,900),Image.LANCZOS); sc.save(O+'ev_scene.webp',quality=82)   # the strip under the domes/minarets: no religious symbols
a=np.asarray(Image.open(P+'wheel_frame.jpg').convert('RGB')).astype(int); h,w=a.shape[:2]
# the hole: the white area around the middle -> a clean circle
wm=(a.min(-1)>215); lb,_=ndi.label(wm); hole=lb==lb[h*400//768,w//2]; ys,xs=np.where(hole); cy,cx=(ys.min()+ys.max())/2,(xs.min()+xs.max())/2; R=(xs.max()-xs.min())/2
f=cut(a,[(h*400//768,w//2)]); bb=Image.fromarray(np.dstack([a,np.full((h,w),255)]).astype(np.uint8),'RGBA')
A=np.asarray(cut(a,[(h*400//768,w//2)]).convert('RGBA')).copy()
# redo with the geometric hole (cut() crops; recompute on full size)
bg=np.median(np.concatenate([a[:5].reshape(-1,3),a[-5:].reshape(-1,3)]),0); near=(np.abs(a-bg).max(-1)<26)|((a.max(-1)-a.min(-1)<16)&(a.min(-1)>200))
lb2,_=ndi.label(near); keep=set(np.unique(np.concatenate([lb2[0],lb2[-1],lb2[:,0],lb2[:,-1]])))-{0}; m=np.isin(lb2,list(keep))
Y,X=np.mgrid[0:h,0:w]; m|=((Y-cy)**2+(X-cx)**2)<(R+11)**2
al=(255*(1-ndi.gaussian_filter(m.astype(float),.8))).astype(np.uint8); im=Image.fromarray(np.dstack([a,al]).astype(np.uint8),'RGBA'); bx=im.getbbox(); f=im.crop(bx)
print('hole', round((cx-bx[0])/f.size[0],4), round((cy-bx[1])/f.size[1],4), round((R+11)*2/f.size[0],4))

print('frame', f.size); f.thumbnail((600,600),Image.LANCZOS); f.save(O+'wheel_frame.webp',quality=88); print(f.size, t.size, sc.size)
