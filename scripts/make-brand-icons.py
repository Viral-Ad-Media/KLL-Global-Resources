# Regenerates the favicon, app icons and share image in public/ from the KLL logo.
# Usage: python3 scripts/make-brand-icons.py public/wp-content/uploads/2020/04/KLL-Logo_Artboard-2.png public Montserrat.ttf
# Montserrat (variable, OFL) comes from https://fonts.google.com/specimen/Montserrat; it matches the logo lettering.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageChops
NAVY=(40,61,98); GOLD=(200,172,72); WHITE=(255,255,255)
FONT=sys.argv[3]; LOGO=sys.argv[1]; OUT=sys.argv[2]
def font(size,w):
    f=ImageFont.truetype(FONT,size); f.set_variation_by_axes([w]); return f
def centered(d,text,f,cx,cy,fill):
    l,t,r,b=d.textbbox((0,0),text,font=f); d.text((cx-(l+r)/2,cy-(t+b)/2),text,font=f,fill=fill)

def mark(size, full_bleed=False, small=False, safe=1.0):
    S=size*8; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    if full_bleed: d.rectangle((0,0,S,S),fill=NAVY)
    else: d.rounded_rectangle((0,0,S-1,S-1),radius=int(S*(0.18 if not small else 0.2)),fill=NAVY)
    c=S/2
    if small:
        centered(d,'KLL',font(int(S*0.46),800),c,c,WHITE)
    else:
        k=safe
        fw,fh=S*0.70*k,S*0.40*k; st=max(2,int(S*0.022*k))
        d.rounded_rectangle((c-fw/2,c-fh/2-S*0.02*k,c+fw/2,c+fh/2-S*0.02*k),radius=int(S*0.05*k),outline=WHITE,width=st)
        centered(d,'KLL',font(int(S*0.25*k),600),c,c-S*0.02*k,WHITE)
        bw=S*0.22*k; y=c+fh/2+S*0.07*k
        d.rounded_rectangle((c-bw/2,y,c+bw/2,y+S*0.028*k),radius=int(S*0.014*k),fill=GOLD)
    return im.resize((size,size),Image.LANCZOS)

mark(512).save(f'{OUT}/icon.png',optimize=True)
mark(192).save(f'{OUT}/icon-192.png',optimize=True)
mark(180,full_bleed=True).convert('RGB').save(f'{OUT}/apple-icon.png',optimize=True)
mark(512,full_bleed=True,safe=0.82).convert('RGB').save(f'{OUT}/icon-maskable-512.png',optimize=True)
ico=[mark(s,small=True) for s in (16,32,48)]
ico[2].save(f'{OUT}/favicon.ico',sizes=[(16,16),(32,32),(48,48)],append_images=ico[:2])

# Share image: logo in white on navy
W,H=1200,630; S=2
og=Image.new('RGB',(W*S,H*S),NAVY); d=ImageDraw.Draw(og)
logo=Image.open(LOGO).convert('RGBA')
a=logo.split()[3]; dark=ImageChops.invert(logo.convert('L'))
mask=ImageChops.multiply(a,dark); bbox=mask.getbbox(); mask=mask.crop(bbox)
lw=int(620*S); lh=int(mask.height*lw/mask.width); mask=mask.resize((lw,lh),Image.LANCZOS)
ly=int(120*S); og.paste(Image.new('RGB',(lw,lh),WHITE),((W*S-lw)//2,ly),mask)
y=ly+lh+int(52*S); d.rounded_rectangle((W*S/2-60*S,y,W*S/2+60*S,y+5*S),radius=3*S,fill=GOLD)
centered(d,'Supply Chain Inspection, Procurement & Assurance',font(40*S,600),W*S/2,y+int(70*S),WHITE)
centered(d,'HOUSTON, TEXAS  ·  WWW.KLLGLOBALRESOURCES.COM',font(22*S,500),W*S/2,y+int(130*S),GOLD)
og.resize((W,H),Image.LANCZOS).save(f'{OUT}/og-image.png',optimize=True)
