"""Puts the designs of the last fight on sheets with words, for the owner. Usage: python design_sheets.py outdir"""
from design_fight import *; import design_fight as DF, glob
from PIL import ImageFont,ImageDraw
FT=sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art_pipeline','fonts','*.ttf')))
def font(n): return ImageFont.truetype(FT[0],n)
BGC=(24,18,46); INK=(236,228,250); GOL=(243,215,156); DIM=(168,154,208)
def text(im,x,y,t,n=30,c=INK,a='la'): ImageDraw.Draw(im).text((x,y),t,font=font(n),fill=c,anchor=a)
def I(o,z=1): return Image.fromarray(big(o,z))
def put(im,o,z,x,y): p=I(o,z); im.paste(p,(int(x),int(y)),p)
def pic_change():
    """half of his face is already sky"""
    w,h=W,H2; o=cv(w,h); o[...,3]=255; Y,X=grid(o); o[...,:3]=np.where((X+fbm(h,w,20,3)*60>228)[...,None],nebula(h,w,21),ramp_at(C('0a0716','150e2c','24174a'),np.clip(1-np.hypot((X-196)/260.,(Y-90)/170.),0,1),bayer(h,w),.8)); L=(-.5,-.75); k=K(w,h,196,98,2.0); halo_ring(k,2,-8,66,False); hairback(k,0,4,.5,HR,L); k.f([(-14,34),(14,34),(18,70),(-18,70)],SKN,9,.26,9,L); b=K(w,h,196,98,2.9); b.o=k.o; chest(b,0,48,L); shoulder(b,1,36,48,1.,None,L); shoulder(b,-1,-36,48,1.,None,L); a=k.o; m=(a[...,3]>0)&(X>200+(fbm(h,w,12,6)-.5)*50); lum=px.lab(a[...,:3])[...,0]/100.; gd=m&(a[...,0].astype(int)-a[...,2]>18); N=ramp_at(NEB[:5],fbm(h,w,20,8)*.4+lum*1.05-.12,bayer(h,w),.7); a[m,:3]=N[m]; a[gd,:3]=AUR[3]
    f=head(k,0,0,1.,.52,L); r=rnd(8)
    for p in([(1,-30),(-4,-22),(-6,-14),(-13,-11),(-20,-14)],[(1,12),(-6,17),(-9,24),(-15,27),(-18,36)],[(0,42),(-7,44),(-11,49)],[(-9,24),(-17,20),(-23,22)],[(-4,-22),(-10,-26),(-12,-33)],[(-15,27),(-22,30)]): [ink(k.o,k.ln(p,u,u*.5)&f,c) for u,c in((1.5,AUR[1]),(.75,AUR[4]))]
    hairfront(k,0,0,HR,.5,L); z=k.o; q=(z[...,3]>0)&(X>214)&(px.lab(z[...,:3])[...,0]<32); z[q,:3]=ramp_at(NEB[:4],px.lab(z[...,:3])[...,0]/30.+(fbm(h,w,16,4)-.5)*.5,bayer(h,w),.7)[q]; s=q&(r.rand(h,w)<.02); z[s,:3]=255; rim(z,H('d8b8ff'),-1,0,.9); over(o,z); glow(o,250,104,60,(110,60,230),.6); motes(o,70,6,AUR[2:]); return o
def pic_far():
    """shot 1: the long way to the throne, from the gate"""
    q=seated(); o=DV.build([(DV.CY-DV.RY+72,q,DV.CX-44)]); o=o[82:82+H2,DV.CX-200:DV.CX+200].copy(); d=o[...,:3].astype(float); Y,X=grid(o); v=np.clip(1.12-np.hypot((X-200)/300.,(Y-80)/230.)*.62,.42,1.); v=np.floor(v*8+bayer(*X.shape))/8; o[...,:3]=np.clip(d*v[...,None],0,255); a=hero_small(); s=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA); s[...,3]=np.where(s[...,3]>110,255,0); shadow(o,200,219,9,3); over(o,s,193,219-28); return o
def sheet_film(out):
    L=[(pic_far,'1  You walk in. Nobody stops you.'),(pic_throne,'2  He sleeps. The broken scythe lies over his hip.'),(pic_eyes,'3  The scythe starts to glow. He feels you.'),(pic_memory,'4  What he did, long ago.'),(pic_rise,'5  He stands up. The stones lift off the floor.'),(pic_change,'6  Phase 2 starts: half of him is already sky.'),(pic_cosmic,'7  Full cosmic.')]
    cw,ch=800,450; im=Image.new('RGB',(cw*2+60,84+(ch+66)*3+(int(ch*1.5)+66)+20),BGC); text(im,20,20,'CUTSCENES',44,GOL)
    for i,(f,t) in enumerate(L):
        o=f(); o=o[:H2]
        if i<6: x,y,z=20+(i%2)*(cw+20),84+(i//2)*(ch+66),2; put(im,o,z,x,y); text(im,x,y+ch+10,t,30)
        else: p=I(o,4).resize((int(cw*1.5),int(ch*1.5)),0); x=(im.width-p.width)//2; y=84+3*(ch+66); im.paste(p,(x,y)); text(im,im.width//2,y+p.height+10,t,30,INK,'ma')
    im.save(out)
def sheet_him(out):
    im=Image.new('RGB',(1720,1980),BGC); d=ImageDraw.Draw(im); text(im,24,18,'THE FIGURES',44,GOL)
    for r,cs in enumerate((0,1)):
        y=84+r*470; d.rectangle((20,y,1700,y+440),fill=(72,62,112) if not cs else (34,24,66)); text(im,36,y+12,('PHASE 1','PHASE 2')[r],34,GOL); x=60
        for v in('down','right','up','pose'): a=ender(v,bool(cs)); put(im,a,4,x,y+424-a.shape[0]*4); x+=a.shape[1]*4+34
        s=sword(.36,True,0,bool(cs)); put(im,s,4,1000,y+6) if 0 else None; put(im,s,4,980,y+4); h_=hero_small(); put(im,h_,2,1220,y+424-h_.shape[0]*2); text(im,1246,y+424-h_.shape[0]*2-36,'you',26,DIM,'ma')
        text(im,1330,y+70,('His armor, cape and','The light runs through')[r],28); text(im,1330,y+104,('broken stone ring are','his veins to his hands,')[r],28); text(im,1330,y+138,('from your picture. He','head and feet. Armor and')[r],28); text(im,1330,y+172,('is three times as tall','cape turn into sky with')[r],28); text(im,1330,y+206,('as you.','stars that move.')[r],28)
    y=1040; d.rectangle((20,y,860,y+900),fill=(46,40,72)); text(im,36,y+12,'HIS SWORD',34,GOL); put(im,sword(.95),3,60,y+34); text(im,430,y+90,'It felled Death.',28); text(im,430,y+126,'Raven skull, ring of',28); text(im,430,y+160,'thorns, torn ribbons,',28); text(im,430,y+194,'purple fire.',28)
    a,b=scythe_parts(.62); text(im,430,y+330,"DEATH'S SCYTHE",34,GOL); put(im,a,3,400,y+380); put(im,b,3,560,y+590); text(im,430,y+700,'Broken in two.',28); text(im,430,y+734,'After he stands up it',28); text(im,430,y+768,'lies on the arena floor.',28)
    d.rectangle((880,y,1700,y+430),fill=(38,36,62)); text(im,896,y+12,'THE LOST SOULS',34,GOL); [put(im,soul(.9,k,k==1),3,900+k*196,y+60) for k in range(2)]; [text(im,1320,y+90+i*34,t,28) for i,t in enumerate(('He calls them in both','phases. One hit and a','soul is gone. Hit him,','and all of them are gone.'))]
    d.rectangle((880,y+450,1700,y+900),fill=(66,58,96)); text(im,896,y+462,'YOUR ARMOR: THE ASH CLOAK',34,GOL); x=910
    for v in('front','right','up','left'): q=hero_small() if v=='front' else armor_view(v); put(im,q,6,x,y+880-q.shape[0]*6); x+=190+(0 if v!='front' else -10)
    im.save(out)
NAMES=[('Night Cut','Three wide sword strokes, the last one is late'),('Grave Line','Sword into the floor, a line of light races to you'),('Closer','He is gone, a mark shows where he comes back'),('The Lost','Special: souls rise and drift to you. One hit is enough'),('Hunger','A black hole pulls you in, he waits beside it'),('Falling Sky','Stars fall on the marks'),('Orbit','Rings of light with one gap each. Find the gap'),('The Last Hour','Souls, a crown of swords, then all at once')]
def sheet_moves(out):
    im=Image.new('RGB',(480*2+80,84+4*(300+92)+110),BGC); text(im,26,18,'THE FIGHT',44,GOL); y=84
    for i,f in enumerate(MOVES):
        if i in(0,4): text(im,26,y,('PHASE 1   The man with the sword','PHASE 2   The sky')[i//4],32,GOL); y+=46
        x=26+(i%2)*508; im.paste(I(f()).convert('RGB'),(x,y)); text(im,x,y+306,NAMES[i][0],30); text(im,x,y+340,NAMES[i][1],20,DIM)
        if i%2: y+=392
    im.save(out)
if __name__=='__main__':
    D=sys.argv[1]; os.makedirs(D,exist_ok=True); sheet_film(f'{D}/3 Cutscenes.png'); sheet_him(f'{D}/2 The figures.png'); sheet_moves(f'{D}/4 The fight.png')
    q=seated(); o=DV.build([(DV.CY-DV.RY+72,q,DV.CX-44)]); g=big(o,2); a=hero_small(); over(g,a,2*147-a.shape[1]//2,2*577-a.shape[0]); Image.fromarray(g[...,:3]).save(f'{D}/1 The arena.png')
