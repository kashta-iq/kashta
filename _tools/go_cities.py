# 9.4.17 Gemini city scenes (11 cities) + the landmarks of the 5 new cities
import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
P='/home/claude/pend/_pending/cities/'; O='/home/claude/kashta/cards/go/'
SC={1:1,2:2,3:3,4:4,5:5,6:6,7:7,8:9,9:11,10:13,11:15}          # city number -> scene picture
LM={7:8,8:10,9:12,10:14,11:16}                                   # new city -> landmark sheet
D=[(285,372),(517,370),(138,550),(636,558),(390,700)]; DW=225
PADS={c:(D,DW) for c in SC}; PADS[7]=([(310,548),(486,532),(190,668),(580,686),(392,798)],150)
out={}
for c,g in SC.items():
    im=Image.open(f'{P}g{g}.jpg').convert('RGB'); W,H=im.size
    im.resize((720,round(H*720/W)),Image.LANCZOS).save(O+f'cs{c}.webp',quality=80)
    pads,pw=PADS[c]; out[c-1]={'r':round(W/H,4),'s':[[round(x/W*100,1),round(y/H*100,1),round(pw/W*100*1.05,1)] for x,y in pads]}
def cutsheet(path):
    a=np.asarray(Image.open(path).convert('RGB')).astype(int)
    bg=np.median(np.concatenate([a[:5].reshape(-1,3),a[-5:].reshape(-1,3)]),0)
    near=(np.abs(a-bg).max(-1)<24)|((a.max(-1)-a.min(-1)<14)&(a.min(-1)>190))
    lb,_=ndi.label(near); keep=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    fg=~np.isin(lb,list(keep)); fg=ndi.binary_opening(fg,np.ones((3,3))); fg=ndi.binary_fill_holes(fg)
    big=ndi.binary_dilation(fg,np.ones((25,25)))           # join a landmark's parts (birds, flags)
    lb2,n=ndi.label(big); objs=ndi.find_objects(lb2); items=[]
    for i,sl in enumerate(objs):
        if (sl[0].stop-sl[0].start)*(sl[1].stop-sl[1].start)<20000: continue
        items.append(sl)
    items.sort(key=lambda sl:((sl[0].start+sl[0].stop)//2>a.shape[0]//2,(sl[1].start+sl[1].stop)/2))
    res=[]
    for sl in items[:5]:
        m=(fg&(lb2[...,]==lb2[(sl[0].start+sl[0].stop)//2,(sl[1].start+sl[1].stop)//2] if False else fg))[sl]
        al=(ndi.gaussian_filter(m.astype(float),.7)*255).astype(np.uint8)
        im=Image.fromarray(np.dstack([a[sl],al]).astype(np.uint8),'RGBA'); im=im.crop(im.getbbox()); im.thumbnail((300,300),Image.LANCZOS); res.append(im)
    return res
for c,g in LM.items():
    L=cutsheet(f'{P}g{g}.jpg'); print(c,len(L),[x.size for x in L])
    for j,im in enumerate(L): im.save(O+f'c{c}_{j+1}.webp',quality=86)
print(json.dumps(out,separators=(',',':')))
