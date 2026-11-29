# a boss picture -> cards/ar/boss<n>.webp (round face). usage: bosscrop.py src n cx cy size  (fractions of width/height; size of width)
import sys
from PIL import Image, ImageDraw
src,n,cx,cy,sz=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
im=Image.open(src).convert('RGB'); W,H=im.size; s=int(W*sz); x=int(W*cx); y=int(H*cy)
c=im.crop((x-s//2,y-s//2,x+s//2,y+s//2)).resize((220,220),Image.LANCZOS).convert('RGBA'); m=Image.new('L',(220,220),0); ImageDraw.Draw(m).ellipse((0,0,219,219),fill=255); c.putalpha(m)
c.save(f'/home/claude/kashta/cards/ar/boss{n}.webp',quality=86); c.save(f'/tmp/b{n}.png')
