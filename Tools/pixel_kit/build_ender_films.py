"""The three films of the last boss: he wakes, he becomes the sky, he sleeps. Everything moves: cape, hair, light, stones, sky.
The fourth film, the change of the traveler, is in build_reborn.py and comes along here.
Writes Game/assets/films/d*.png and Game/scripts/ui/dray_films.gd.  python build_ender_films.py [show FILM SHOT sec sec ...]"""
import sys; ARGV=sys.argv[1:]; sys.argv=['x']
import ender_film as EF; from ender_film import *; import build_films as BF, design_void as DV; from build_void import OUT as VD
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','..','Game','assets','films'); LAY=BF.LAY; V=BF.V; NEED=None
def sv(n,o,fr=1): LAY[n]=(o,fr)
def part(f,which,a=0.,p=0.,*x):
    EF.ONLY=which; EF.AN.update(a=a,p=p); o=f(*x); EF.ONLY=None; EF.AN.update(a=0.,p=0.); return o
def loop(f,which,n,a,*x): return np.concatenate([part(f,which,a,2*math.pi*i/n,*x) for i in range(n)],1)
def trim(w,h,x,y,r,c,ry=None,p=1.4,st=6): return BF.light(w,h,x,y,r,c,ry,p,st)
def png(n): return np.array(Image.open(f'{VD}/{n}.png').convert('RGBA'))
def far():
    b=png('base'); X0=DV.CX-210; sv('d1_hall',b[0:340,X0:X0+420].copy()); s=png('sky'); sv('d1_sky',s[60:420,380:820].copy()); a=png('asleep'); sv('d1_dray',a,8); sv('d1_fall',png('fall'),4); sv('d1_hero',np.concatenate([BF.hero(k,.62,.55,H('b8a0ff')) for k in range(6)],1),6); sv('d1_beam',trim(420,340,210,150,190,(60,40,110),170,1.3))
def seat():
    sv('d2_back',part(pic_throne,'back')); sv('d2_fig',loop(pic_throne,'fig',8,3.2),8); sv('d2_glow',trim(400,237,134,134,60,(110,66,200),52,1.4)); sv('d2_candle',trim(400,237,40,186,70,(110,70,34),60,1.3)); sv('d2_candle2',trim(400,237,360,186,70,(110,70,34),60,1.3))
def close():
    """his hand on the broken scythe"""
    w,h=440,210; fr=[]
    for i in range(6):
        k=K(w,h,214,-18,2.5); o=k.o; o[...]=0; L=(-.45,-.9); k.f([(-120,-30),(-120,90),(120,90),(120,-30)],CPE,40,.30,3,L,1.2,.35,False); faulds(k,0,6,L,.8); greave(k,-18,6,-31,16,-34,92,L,60); greave(k,18,6,32,16,36,92,L,70); tabard(k,0,14,70,12,L); o[...,:3]=(o[...,:3]*.72).astype(np.uint8)
        a,_=scythe_parts(2.35); a=turn(a,-5); over(o,a,-38,-200); t=[0,0,.4,1,1,.7][i]; q=K(w,h,300,96,2.5); arm(q,(60,-46),(44,-14),(16,-2),sd=80); hand(q,[[(17,-6),(6,-9-3*t),(0,3-2*t)],[(17,-3),(4,-5-3*t),(-2,8-3*t)],[(18,1),(5,1-2*t),(-1,13-3*t)],[(19,-8),(12,-13-2*t),(4,-12-2*t)]],5.2); over(o,q.o); rim(o,H('b8a4f0'),0,1,.4); fr.append(o)
    sv('d3_lap',np.concatenate(fr,1),6); z=cv(w,h); z[...,3]=255; z[...,:3]=C('0c0918')[0]; sv('d3_back',z); sv('d3_glow',trim(w,h,132,96,120,(120,70,230),90,1.4)); sv('d3_core',trim(w,h,132,96,30,(210,180,255),28,1.1,5))
def eyes():
    sv('d4_back',part(pic_eyes,'back')) if False else None; w,h=W,H2; YY,XX=np.mgrid[0:h,0:w]; sv('d4_back',sky(w,h,C('0a0716','150e2c','24174a','34206a'),.8,np.clip(1.1-np.hypot((XX-250)/260.,(YY-70)/170.),0,1))); fr=[]
    for i,e in enumerate((0,0,0,.3,.7,1.,1.,1.)): fr.append(part(pic_eyes,'fig',2.4,2*math.pi*i/8,e))
    sv('d4_face',np.concatenate(fr,1),8); g=cv(w,h); 
    a=trim(w,h,196-27,104,40,(110,56,220),16,1.2); b=trim(w,h,196+27,104,40,(110,56,220),16,1.2); g[...,:3]=np.clip(a[...,:3].astype(int)+b[...,:3],0,255); g[...,3]=np.maximum(a[...,3],b[...,3]); sv('d4_glow',g)
def memory(): sv('d5_all',loop(pic_memory,None,6,5.),6); sv('d5_light',trim(400,237,196,92,170,(120,90,170),110,1.2))
def rise():
    sv('d6_back',part(pic_rise,'back')); sv('d6_fig',loop(pic_rise,'fig',8,5.),8); sv('d6_glow',trim(400,237,212,96,190,(70,44,150),150,1.3))
    for i,(a,b,s) in enumerate(((32,26,4),(18,14,2),(12,10,8))): r_=rock(a,b,s); rim(r_,H('c8a8ff'),1,0,.6); sv(f'd6_rock{i}',r_)
    a,b=scythe_parts(.62); sv('d6_blade',turn(a,24)); sv('d6_shaft',turn(b,-24))
def face(c,e,ph):
    w,h=W,H2; EF.AN.update(a=3.4,p=ph); L=(-.5,-.75); k=K(w,h,196,98,2.0); halo_ring(k,2,-8,66,c>.6); hairback(k,0,4,.3+.3*c,HR,L); gorget(k,L); b=K(w,h,196,98,2.9); b.o=k.o; chest(b,0,40,L); shoulder(b,1,36,40,1.,None,L); shoulder(b,-1,-36,40,1.,None,L); a=k.o; YY,X=np.mgrid[0:h,0:w]; edge=330-280*c; m=(a[...,3]>0)&(X>edge+(fbm(h,w,12,6)-.5)*60); lum=px.lab(a[...,:3])[...,0]/100.; gd=m&(a[...,0].astype(int)-a[...,2]>18); N=ramp_at(NEB[:5],fbm(h,w,20,8)*.4+lum*1.05-.12,bayer(h,w),.7); a[m,:3]=N[m]; a[gd,:3]=AUR[3]
    f=head(k,0,0,e,c,L)
    if .08<c<.97:
        d=27-54*c
        for p in([(d,-28),(d-7,-20),(d-9,-11),(d-16,-9)],[(d,12),(d-8,17),(d-11,25),(d-18,28)],[(d,42),(d-8,45),(d-12,50)],[(d-11,25),(d-20,20)]): [ink(k.o,k.ln(p,u,u*.5)&f,q) for u,q in((1.5,AUR[1]),(.75,AUR[4]))]
    HC=[lerp(p,q,c*.7) for p,q in zip(HR,C('140a34','2a1460','4c2a98','7c50d8','c8a4ff'))]; hairfront(k,0,0,HC,.4+.4*c,L); z=k.o; s=(z[...,3]>0)&m&(rnd(8).rand(h,w)<.012); z[s,:3]=255; rim(z,H('d8b8ff') if c>.3 else H('9c80e8'),-1,0,.8); EF.AN.update(a=0.,p=0.); return z
def change():
    w,h=W,H2; cs=(0,0,.12,.28,.45,.62,.82,1.); sv('d7_face',np.concatenate([face(c,1.,2*math.pi*i/8) for i,c in enumerate(cs)],1),8); YY,XX=np.mgrid[0:h,0:w]; sv('d7_dark',sky(w,h,C('0a0716','150e2c','24174a','34206a'),.8,np.clip(1.05-np.hypot((XX-196)/260.,(YY-90)/170.),0,1))); n=cv(520,240); n[...,3]=255; n[...,:3]=np.clip(nebula(240,520,21)*.9,0,255); stars(n,240,3,C('b8a0ff','ffffff','ffffff'),236); sv('d7_sky',n); sv('d7_glow',trim(w,h,196,100,190,(80,44,170),110,1.3))
PL=[]
def window():
    w,h=440,220; o=hall(w,h,220,214,260,50); f=o.copy(); m=arch(w,h,220-130+5,220+130-5,214-250+6,214); m&=np.mgrid[0:h,0:w][0]<212; q=np.zeros((h,w,3)); q[:]=np.clip(nebula(h,w,77)*1.15,0,255); f[m,:3]=q[m]; e=m&~ndi.binary_erosion(m,np.ones((3,3)),iterations=2); f[e,:3]=C('05030d')[0]; sv('d8_open',f); sv('d8_shut',o); r=rnd(5); pts=[(r.uniform(95,345),r.uniform(5,205)) for _ in range(20)]; Y,X=np.mgrid[0:h,0:w]; D=np.stack([np.hypot(X-x,Y-y) for x,y in pts]).argmin(0); PL.clear(); fr=0
    cr=cv(w,h); ed=m&((D!=np.roll(D,1,0))|(D!=np.roll(D,1,1))); ink(cr,ndi.binary_dilation(ed)&m,AUR[1]); ink(cr,ed,H('ffffff')); sv('d8_crack',cr)
    for i,(x,y) in enumerate(pts):
        z=m&(D==i)
        if z.sum()<60: continue
        ys,xs=np.where(z); p=cv(xs.max()-xs.min()+1,ys.max()-ys.min()+1); p[ys-ys.min(),xs-xs.min()]=o[ys,xs]; rim(p,H('ffffff'),1,1,.7); sv(f'd8_p{i}',p); PL.append((i,int(xs.min()),int(ys.min()),x,y))
    k=part(pic_rise,'fig',0,0); s=K_sil(k); sv('d8_man',s)
def K_sil(o):
    s=o.copy(); m=s[...,3]>0; s[m,:3]=np.clip(s[m,:3]*.22+np.array(H('120a24'))*.8,0,255).astype(np.uint8); rim(s,H('c8a0ff'),1,0,.9); rim(s,H('c8a0ff'),-1,0,.9); rim(s,H('f0e0ff'),0,1,.9); return s
def cosmic():
    sv('d9_back',loop(pic_cosmic,'back',8,0.),8); sv('d9_fig',loop(pic_cosmic,'fig',8,6.),8); fr=[]
    for i in range(6):
        o=cv(60,60); a=i/6*2*math.pi; r=8+.8*math.sin(a); X,Y=np.mgrid[0:60,0:60][1]-30,np.mgrid[0:60,0:60][0]-30; d=np.hypot(X,Y); an=np.arctan2(Y,X); q=(np.sin(an*3+np.log(d+1)*7-a)>.2)&(d<27)&(d>r)&(bayer(60,60)<1.1-d/27.); ink(o,q,AUR[2]); ink(o,d<r+2,AUR[4]); ink(o,d<r,C('05030d')[0]); ink(o,(np.hypot(X/22.,Y/6.)<1)&(np.hypot(X/19.,Y/3.6)>1)&~((d<r)&(Y<0)),AUR[4]); fr.append(o)
    sv('d9_hole',np.concatenate(fr,1),6); sv('d9_light',trim(400,237,200,80,190,(90,50,190),130,1.3)); [sv(f'd9_rock{i}',(lambda r_:(rim(r_,AUR[3],1,0,.8),r_)[1])(rock(a,b,s))) for i,(a,b,s) in enumerate(((34,26,4),(20,18,7),(14,12,5)))]
def sleep():
    sv('d10_fig',np.concatenate([part(pic_throne,'fig',2.6,2*math.pi*i/8,e) for i,e in enumerate((1.,1.,.8,.6,.4,.2,0.,0.))],1),8)
def films():
    A=lambda **k:k; hall_=lambda y0,y1,at:[['d1_sky',V(-60,y0*.35-10),V(-60,y1*.35-10),A(at=at)],['d1_hall',V(-50,y0),V(-50,y1),A(at=at)]]
    fx=lambda n:DV.PARTS.get(n)
    def far_(y0,y1,at): X0=DV.CX-210; return hall_(y0,y1,at)+[['d1_fall',V(FL[0][0]-X0+0,FL[0][1]),V(FL[0][0]-X0,FL[0][1]),A(on=1,frames=4,fps=8.)],['d1_fall',V(FL[1][0]-X0,FL[1][1]),V(FL[1][0]-X0,FL[1][1]),A(on=1,frames=4,fps=8.)],['d1_dray',V(210-50,DV.CY-DV.RY+58-108+10),V(210-50,DV.CY-DV.RY+58-108+10),A(on=1,frames=8,fps=5.)],['d1_beam',V(0,0),V(0,0),A(on=1,add=True,beat=[.18,.4])]]
    FL=json.load(open(f'{VD}/void.json'))['falls']; sh=[]
    for i,x,y,cx,cy in PL: d=(cx-220)/130.; sh.append([f'd8_p{i}',V(x-60,y-30),V(x-60,y-30),A(go=1.5+.012*i,fly=V(d*120+((i*37)%40-20),-60-((i*53)%80)))])
    return dict(wake=dict(music='',wind=True,shots=[
      dict(time=12.5,open=2.4,lines=[[1.6,'At the end of everything there is a chair.'],[6.4,'The man in it drank the golden potion, a thousand years ago.']],layers=far_(-6,-162,8.5)+[['d1_hero',V(106,150),V(106,52),A(frames=6,fps=7.,step=.8,go=6.5,at=12.)]],specks=['soul',26],events=[[7.2,'sound','step'],[8.3,'sound','step'],[9.4,'sound','step'],[10.5,'sound','step']]),
      dict(time=11.,join='dark',lines=[[1.,'But nobody lives forever as long as Death comes by.'],[5.6,'So he broke Death in two, and kept the pieces.']],layers=[['d2_back',V(-40,-100),V(-40,-6),A(at=9.5)],['d2_candle',V(0,0),V(0,0),A(on=0,add=True,beat=[.9,.5])],['d2_candle2',V(0,0),V(0,0),A(on=0,add=True,beat=[.7,.5])],['d2_fig',V(0,0),V(0,0),A(on=0,frames=8,fps=7.)],['d2_glow',V(0,0),V(0,0),A(on=0,add=True,beat=[.35,.9])]],specks=['dust',50],events=[]),
      dict(time=7.,join='cut',lines=[[.8,'Tonight the pieces woke up.']],layers=[['d3_back',V(-60,-30),V(-60,-30)],['d3_lap',V(-70,-40),V(-34,-30),A(frames=6,fps=4.,once=True,start=3.4)],['d3_glow',V(0,0),V(0,0),A(on=1,add=True,show=1.6,fade=1.,beat=[.9,.8])],['d3_core',V(0,0),V(0,0),A(on=1,add=True,show=1.6,fade=1.,beat=[.9,.9])]],specks=['soul',30],events=[[1.6,'sound','shrine'],[3.4,'sound','charge'],[3.6,'shake',.3]]),
      dict(time=8.,join='cut',lines=[[3.2,'"That cold..."'],[5.6,'"Not again."']],layers=[['d4_back',V(-40,-40),V(-40,-40)],['d4_face',V(-36,-46),V(-36,-32),A(frames=8,fps=3.4,once=True,start=1.2)],['d4_glow',V(0,0),V(0,0),A(on=1,add=True,show=2.3,fade=.5,beat=[.5,.35])]],specks=['soul',40],events=[[2.3,'sound','thunder_far'],[2.4,'shake',.4]]),
      dict(time=11.,lines=[[1.,'Last time he waited for it behind the door, with a sword.'],[6.,'Ever since, his potion works just fine.']],layers=[['d5_all',V(-6,-80),V(-70,-50),A(frames=6,fps=8.)],['d5_light',V(0,0),V(0,0),A(on=0,add=True,beat=[.6,.6])]],specks=['ash',60],events=[[4.8,'sound','swing'],[5.,'flash',('col','ffffff')],[5.,'sound','hit_heavy'],[5.,'sound','slam'],[5.,'shake',1.2],[5.,'specks',160]]),
      dict(time=9.5,join='dark',lines=[],title='Dray',sub='Slayer of Death',title_at=4.6,title_in=.6,low=True,layers=[['d6_back',V(-44,-96),V(-44,-4),A(go=.6,at=5.2)],['d6_glow',V(0,0),V(0,0),A(on=0,add=True,beat=[.6,.5])],['d6_fig',V(0,0),V(0,0),A(on=0,frames=8,fps=9.)],
        ['d6_blade',V(250,60),V(276,86),A(on=0,bob=3.,go=3.,at=4.)],['d6_shaft',V(300,128),V(320,150),A(on=0,bob=2.,go=3.,at=4.)],['d6_rock0',V(22,240),V(22,138),A(on=0,bob=4.,go=1.,at=3.6)],['d6_rock1',V(62,250),V(62,186),A(on=0,bob=3.,go=1.4,at=3.8)],['d6_rock2',V(20,250),V(20,92),A(on=0,bob=5.,go=1.2,at=4.2)],['d6_rock0',V(356,250),V(356,124),A(on=0,bob=4.,go=1.6,at=4.4)],['d6_rock1',V(332,250),V(332,88),A(on=0,bob=5.,go=1.3,at=4.6)],['d6_rock2',V(296,250),V(296,36),A(on=0,bob=4.,go=1.8,at=5.)],['d6_rock2',V(112,250),V(112,56),A(on=0,bob=4.,go=1.5,at=4.8)]],specks=['soul',90],events=[[.6,'sound','charge'],[1.,'shake',.6],[1.8,'shake',.7],[2.6,'shake',.8],[3.4,'shake',.8],[4.4,'sound','thunder_a'],[4.5,'flash',('col','c8a0ff')],[4.5,'shake',1.4]])]),
    sky=dict(music='',wind=True,shots=[
      dict(time=11.5,open=1.,lines=[[.8,'"You think that was enough? For me?"'],[4.6,'"The others took one sip. I drank the whole cup."'],[8.4,'"Look what it made of me."']],layers=[['d7_dark',V(-40,-40),V(-40,-40)],['d7_sky',V(-60,-60),V(-150,-40),A(show=5.4,fade=4.)],['d7_glow',V(-36,-36),V(-36,-36),A(add=True,show=5.,fade=3.,beat=[.6,.4])],['d7_face',V(-36,-44),V(-36,-32),A(frames=8,fps=1.05,once=True,start=2.6)]],specks=['soul',50],events=[[4.6,'sound','thunder_far'],[6.,'sound','shrine'],[8.3,'shake',.5],[9.6,'shake',.8]]),
      dict(time=5.2,join='cut',lines=[],layers=[['d8_open',V(-60,-30),V(-60,-30)],['d8_shut',V(-60,-30),V(-60,-30),A(hide=1.5)],['d8_crack',V(-60,-30),V(-60,-30),A(show=.9,hide=1.5)]]+sh+[['d8_man',V(-52,-34),V(-52,-34)]],specks=['soul',30],events=[[.9,'sound','hit'],[.9,'shake',.5],[1.5,'sound','hit_heavy'],[1.5,'sound','slam'],[1.5,'flash',('col','e8d4ff')],[1.5,'shake',1.8],[1.6,'specks',180],[2.4,'sound','thunder_a'],[2.4,'shake',.9]]),
      dict(time=8.4,join='cut',lines=[],title='Dray',sub='the Devouring Sky',title_at=2.4,title_in=.5,low=True,layers=[['d9_back',V(-40,-70),V(-40,-8),A(at=6.,frames=8,fps=7.)],['d9_light',V(0,0),V(0,0),A(on=0,add=True,beat=[.7,.7])],['d9_fig',V(0,0),V(0,0),A(on=0,frames=8,fps=9.)],['d9_hole',V(53,14),V(53,14),A(on=0,frames=6,fps=10.,bob=2.)],['d9_hole',V(287,14),V(287,14),A(on=0,frames=6,fps=10.,bob=2.)],['d9_rock0',V(14,160),V(40,140),A(on=0,bob=4.,sway=10.)],['d9_rock1',V(372,60),V(352,80),A(on=0,bob=5.,sway=8.)],['d9_rock2',V(20,60),V(44,50),A(on=0,bob=4.,sway=9.)],['d9_rock0',V(360,180),V(330,160),A(on=0,bob=4.,sway=10.)]],specks=['soul',120],events=[[.1,'flash',('col','c8a0ff')],[.1,'sound','thunder_b'],[.2,'shake',1.4],[1.2,'shake',.9],[2.4,'sound','slam'],[2.4,'shake',1.3]])]),
    rest=dict(music='music_ender_throne',wind=True,shots=[
      dict(time=18.,open=1.6,lines=[[1.,'"No. No, no, no. Not like this."'],[4.2,'"Leave that scythe alone. Do you hear me? Don\'t touch it!"'],[8.8,'"I still have some of the gold. One sip, and you never have to die."'],[13.6,'"I\'m not... like the rest of them..."']],layers=[['d2_back',V(-40,-60),V(-40,-4),A(at=9.)],['d2_candle',V(0,0),V(0,0),A(on=0,add=True,beat=[.5,.4])],['d2_candle2',V(0,0),V(0,0),A(on=0,add=True,beat=[.4,.4])],['d10_fig',V(0,0),V(0,0),A(on=0,frames=8,fps=1.6,once=True,start=11.6)],['d2_glow',V(0,0),V(0,0),A(on=0,add=True,beat=[.25,.8])]],specks=['soul',40],events=[])]),**RE.film())
def gd(v):
    if isinstance(v,bool): return 'true' if v else 'false'
    if isinstance(v,tuple) and v[0]=='V': return f'Vector2({v[1]:g}, {v[2]:g})'
    if isinstance(v,tuple) and v[0]=='col': return f'Color("{v[1]}")'
    if isinstance(v,str): return json.dumps(v)
    if isinstance(v,dict): return '{'+', '.join(f'"{a}": {gd(b)}' for a,b in v.items())+'}'
    if isinstance(v,(list,tuple)): return '['+', '.join(gd(q) for q in v)+']'
    return repr(v)
import json; import build_reborn as RE
ALL=(far,seat,close,eyes,memory,rise,change,window,cosmic,sleep)+RE.ALL
if __name__=='__main__':
    if ARGV[:1]==['show']:
        f,n=ARGV[1],int(ARGV[2]); need={'wake':(far,seat,close,eyes,memory,rise),'sky':(change,window,cosmic),'rest':(sleep,far)}[f][n]; need(); f=='rest' and n==0 and seat(); s=films()[f]['shots'][n]; I=[BF.still(s,float(t)) for t in ARGV[3:]]; Image.fromarray(np.concatenate([np.pad(i,((1,1),(1,1),(0,0))) for i in I],1)).resize((322*len(I)*2,280),0).save(f'/tmp/wd/s_{f}{n}.png'); sys.exit()
    for q in ALL: q()
    os.makedirs(OUT,exist_ok=True); [Image.fromarray(o).save(f'{OUT}/{n}.png') for n,(o,_) in LAY.items()]
    F_=films(); L=['class_name DrayFilms','extends RefCounted','## The films of the last boss: he wakes, he becomes the sky, he sleeps, you change. How a shot is written down: see Film.','## Written by Tools/pixel_kit/build_ender_films.py, change timing and text there.','','const LIST := {']
    for a,b in F_.items(): L.append(f'\t"{a}": {{"music": {gd(b["music"])}, "wind": true, "shots": ['); L+=[f'\t\t{gd(s)},' for s in b['shots']]; L.append('\t]},')
    L.append('}'); open(os.path.join(HERE,'..','..','Game','scripts','ui','dray_films.gd'),'w').write('\n'.join(L)+'\n'); print(len(LAY),'pictures',sum(o.shape[0]*o.shape[1] for o,_ in LAY.values())//1000000,'M pixels')
