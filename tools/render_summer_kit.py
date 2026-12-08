# Summer kit post (Sun 27 Dec 2026), approved text from Dan 8 Dec. Run from tools/.
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from render_post import font, wrap, W, GREEN, LIME, WHITE, MARGIN
from PIL import Image, ImageDraw
PH=560
src=Image.open('../brief/photos/relief-rollon-shoulder.jpg').convert('RGB')
s=W/src.width; img=src.resize((W,round(src.height*s)),Image.LANCZOS)
oy=int(img.height*0.30); img=img.crop((0,oy,W,oy+PH))
c=Image.new('RGB',(W,1350),GREEN); c.paste(img,(0,0)); d=ImageDraw.Draw(c)
hf=font('Poppins_800ExtraBold.ttf',64); lh=72; y=600
lines=wrap(d,'The summer kit most baches are missing',hf,W-2*MARGIN); key='missing'
for i,ln in enumerate(lines):
    if key in ln:
        x0=MARGIN+d.textlength(ln[:ln.index(key)],font=hf); x1=x0+d.textlength(key,font=hf)
        b=y+i*lh+hf.getmetrics()[0]; d.rectangle([x0,b+4,x1+6,b+11],fill=LIME)
for i,ln in enumerate(lines): d.text((MARGIN,y+i*lh),ln,font=hf,fill=WHITE)
y+=len(lines)*lh+18
sf=font('Poppins_500Medium.ttf',29)
for ln in wrap(d,"Stock your first-aid kit at today's prices before they rise on 31_December",sf,W-2*MARGIN):
    d.text((MARGIN,y),ln.replace('_',' '),font=sf,fill=WHITE); y+=42
y+=26
bf=font('Poppins_700Bold.ttf',26); mf=font('Poppins_500Medium.ttf',26); L=37
steps=[("For cuts and blisters:","Plasters, blister pads, strapping tape, antiseptic wipes and tweezers."),
("For sprains, strains and knocks:","A crepe bandage, an instant ice pack and X-ZONE Relief Spray, which can be used alongside the ice."),
("For the days after:","X-ZONE Relief Roll-On or X-ZONE Relief Rub for tired, achy muscles and any residual bruising. Roll-ons travel best.")]
tx=MARGIN+48; maxw=W-MARGIN-tx
for lead,body in steps:
    d.ellipse([MARGIN,y+8,MARGIN+22,y+30],fill=LIME)
    words=[(w,bf,LIME if False else WHITE) for w in lead.split()]+[(w,mf,WHITE) for w in body.split()]
    x=tx
    for w,f,col in words:
        ww=d.textlength(w,font=f); sp=d.textlength(' ',font=f)
        if x>tx and x+ww>tx+maxw: x=tx; y+=L
        d.text((x,y),w,font=f,fill=col); x+=ww+sp
    y+=L+16
print('text bottom',y)
lg=Image.open('logo-white.png').convert('RGBA')
c.paste(lg,(W-MARGIN-lg.width+8,1350-48-lg.height),lg)
c.save('../calendar/buffer/media/summer-kit-27dec/post.jpg',quality=95)
