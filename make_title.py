# 제목 오버레이(시안 A) PNG 생성: python make_title.py <화 번호> "<제목>" <출력.png>
import sys
from PIL import Image, ImageDraw, ImageFont
n, title, out = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 720, 1280
im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
F = 'C:/Windows/Fonts/MalangmalangB.ttf'
def ctext(y, t, size, fill, sw):
    f = ImageFont.truetype(F, size)
    while d.textlength(t, font=f) > W - 80:
        size -= 2; f = ImageFont.truetype(F, size)
    w = d.textlength(t, font=f)
    d.text(((W - w) / 2, y), t, font=f, fill=fill, stroke_width=sw, stroke_fill='#4A2B0F')
ctext(118, '달곰이의 양봉일기', 30, '#FFFFFF', 4)
ctext(156, f'{n}화 · {title}', 50, '#FFC93C', 6)
im.save(out)
