import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
P='_pending/'; O='cards/ar/'
def alpha_cut(im, thr=28):
    a=np.asarray(im.convert('RGB')).astype(int); H,W=a.shape[:2]
    bgc=np.median(np.concatenate([a[:6].reshape(-1,3),a[-6:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0)
    near=np.abs(a-bgc).max(-1)<thr
    lb,n=ndi.label(near); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    bg=np.isin(lb,list(edge)); fg=~bg; fg=ndi.binary_opening(fg,np.ones((3,3))); fg=ndi.binary_fill_holes(fg)
    al=ndi.gaussian_filter(fg.astype(float),0.8)
    rgba=np.dstack([a,(np.clip(al,0,1)*255)]).astype(np.uint8)
    return Image.fromarray(rgba,'RGBA'), fg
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
    bb=im.getbbox(); im=im.crop(bb); s=(S-2*pad)/max(im.size); im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
    cv=Image.new('RGBA',(S,S),(0,0,0,0)); cv.alpha_composite(im,((S-im.width)//2,(S-im.height)//2)); return cv
def sheet(src, names, S=128, thr=28, circle=False):
    im=Image.open(P+src).convert('RGB'); rg,fg=alpha_cut(im,thr); R=runs(fg)
    assert len(R)==len(names),(src,R)
    for (x0,x1),n in zip(R,names):
        piece=rg.crop((x0,0,x1,im.height)); piece=fit(piece,S)
        if circle:
            m=Image.new('L',(S,S),0); bb=piece.getbbox(); ImageDraw.Draw(m).ellipse((bb[0]+1,bb[1]+1,bb[2]-2,bb[3]-2),fill=255)
            piece.putalpha(Image.fromarray(np.minimum(np.asarray(piece.getchannel('A')),np.asarray(m))))
        piece.save(O+n+'.webp',quality=90,method=6,lossless=False)
sheet('zalabia/sweets.jpg',['z1','z2','z3','z4','z5','z6'],128)
sheet('da3bala/marbles.jpg',['m1','m2','m3','m4','m5','m6'],96,circle=True)
sheet('da3bala/special_date_bomb.jpg',['mdate','mbomb'],96,thr=70)
rg,_=alpha_cut(Image.open(P+'da3bala/lion_shooter.jpg'),70); fit(rg,256,2).save(O+'lion.webp',quality=90)
for n in ['bg_rasheed','bg_samarra','bg_marshes','bg_babylon']:
    Image.open(P+'da3bala/'+n+'.jpg').convert('RGB').resize((540,960),Image.LANCZOS).save(O+n+'.webp',quality=72,method=6)
Image.open(P+'zalabia/bg_shop.jpg').convert('RGB').resize((540,960),Image.LANCZOS).save(O+'bg_shop.webp',quality=72,method=6)
for g in ['zalabia','da3bala']:
    im=Image.open(P+g+'/icon.jpg').convert('RGB'); W=im.width; m=int(W*(.11 if g=='da3bala' else .12)); im.crop((m,m,W-m,W-m)).resize((192,192),Image.LANCZOS).save(O+'ic_'+g+'.webp',quality=82)
for i in range(1,7):
    im=Image.open(P+f'bosses/boss{i}.jpg').convert('RGB'); W,H=im.size; s=int(W*.78); x0=(W-s)//2; y0=int(H*.03)
    c=im.crop((x0,y0,x0+s,y0+s)).resize((220,220),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(220,220),0); ImageDraw.Draw(m).ellipse((0,0,219,219),fill=255); c.putalpha(m); c.save(O+f'boss{i}.webp',quality=86)
print('ok')
# the date and the bomb: drop the floor shadow (anything under the ball's lower half circle)
for n in ['mdate','mbomb']:
    im=Image.open(O+n+'.webp').convert('RGBA'); a=np.asarray(im).copy(); al=a[...,3]>40
    w=al.sum(1); cy=int(np.argmax(w)); xs=np.where(al[cy])[0]; cx=(xs.min()+xs.max())/2; r=(xs.max()-xs.min())/2
    Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; out=((X-cx)**2+(Y-cy)**2>(r*1.0)**2)&(Y>cy)
    a[out,3]=0; fit(Image.fromarray(a,'RGBA'),96).save(O+n+'.webp',quality=90)
