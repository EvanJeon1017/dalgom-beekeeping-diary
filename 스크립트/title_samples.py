import sys
from PIL import Image, ImageDraw, ImageFont
sp=sys.argv[1]
base=Image.open(sp+'/t_frame.png').convert('RGBA')
W,H=base.size
F='C:/Windows/Fonts/'
import os
def font(n,s):
    for d in (F, os.environ['LOCALAPPDATA']+'/Microsoft/Windows/Fonts/'):
        if os.path.exists(d+n): return ImageFont.truetype(d+n,s)
    raise SystemExit('no font '+n)
def ctext(d,y,t,f,fill,stroke,sw):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke)
SER='달곰이의 양봉일기'; EP='8화 · 분봉 소동'
def A(im):
    d=ImageDraw.Draw(im)
    ctext(d,118,SER,font('MalangmalangB.ttf',30),'#FFFFFF','#4A2B0F',4)
    ctext(d,156,EP,font('MalangmalangB.ttf',50),'#FFC93C','#4A2B0F',6)
def B(im):
    d=ImageDraw.Draw(im)
    f1=font('GmarketSansTTFMedium.ttf',26); f2=font('GmarketSansTTFBold.ttf',40)
    ctext(d,120,SER,f1,'#FFFFFF','#3A2208',3)
    w=d.textlength(EP,font=f2); x0=(W-w)/2-26; y0=158
    d.rounded_rectangle([x0,y0,x0+w+52,y0+64],radius=32,fill='#FFC93C',outline='#4A2B0F',width=4)
    d.text(((W-w)/2,y0+13),EP,font=f2,fill='#4A2B0F')
def C(im):
    d=ImageDraw.Draw(im)
    ctext(d,116,SER,font('HMKMAMI.TTF',34),'#FFE9A8','#4A2B0F',4)
    ctext(d,156,'8화  분봉 소동',font('HMKMMAG.TTF',54),'#FFFFFF','#E08A00',6)
out=Image.new('RGB',(W*3+40,H),'#222')
for i,(fn,name) in enumerate([(A,'A'),(B,'B'),(C,'C')]):
    im=base.copy(); fn(im)
    im.convert('RGB').save(f'{sp}/title_{name}.png')
    out.paste(im.convert('RGB'),(i*(W+20),0))
out.save(sp+'/title_samples.png')
print(W,H)
