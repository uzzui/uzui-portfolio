import sys
from PIL import Image
fs=sys.argv[2:]; out=sys.argv[1]; W=300; n=len(fs); c=min(6,n); r=(n+c-1)//c
S=Image.new('RGB',(W*c,W*r),'white')
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((W,W)); S.paste(im,((i%c)*W,(i//c)*W))
S.save(out)
