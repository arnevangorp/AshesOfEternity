"""Third island, level 1, the secret: the room behind the slab with the sword (after the small picture in ConceptArt/Undead_level1_shore_and_road.png), and what happens when you touch the star."""
import os; os.environ['PLACE']='52x36x1.9'
from hollow_kit import *; import hollow_folk as HF, star_rig as SR, star_boss_maps as SV, star_fight as SF
DK=[H(c) for c in('0b1028','121a3a','1b2850','28396a','3c5288','5c78ac')]; STAR=[H(c) for c in('4a1c8c','8a3ce0','c884ff','f4dcff','ffffff')]
def purple(o,x,y,r=26,t=0.,black=0.):
    """the star: a small one, with two thin rings around it that turn. black = how far it has gone out"""
    Y,X=np.mgrid[0:Hh,0:W]; d=np.hypot(X-x,Y-y); B=F.bayer(Hh,W); g=np.clip(1-d/(r*4.2),0,1)**1.5*(1-black); g=np.floor(g*7+B*.9)/7; z=o[...,:3].astype(float); z=z+(np.array((170,90,255.))-z*.2)*(g*.75)[...,None]; o[...,:3]=np.clip(z,0,255).astype(np.uint8)
    for a,b,q in((1.7,.52,.5),(1.35,.36,-.6)): u=(X-x)*math.cos(q+t)+(Y-y)*math.sin(q+t); v=-(X-x)*math.sin(q+t)+(Y-y)*math.cos(q+t); e=np.hypot(u/(r*a),v/(r*b)); m=np.abs(e-1)<.055; o[m,:3]=STAR[2]
    u,v=np.abs(X-x),np.abs(Y-y); s_=(u/(r*1.5))**.62+(v/(r*1.5))**.62; [o.__setitem__((s_<k,slice(0,3)),c) for k,c in((1.,STAR[1]),(.80,STAR[2]),(.60,STAR[3]),(.42,STAR[4]))]
    if black>0: m=d<r*1.6*black; o[m,:3]=H('06030f'); m=(d>=r*1.6*black)&(d<r*1.6*black+3); o[m,:3]=STAR[3]
def room(black=0.,ray=True):
    s=type('R',(),{})(); o=cv(W,Hh); o[...,:3]=H('070a1c'); o[...,3]=255; Y,X=np.mgrid[0:Hh,0:W]; cx=W/2; B=F.bayer(Hh,W); wl=250           # wl = where the wall meets the floor
    floor=(Y>=wl)&(np.abs(X-cx)<330-np.clip((Y-520)*3,0,999))&(Y<560); pav=np.tile(KK.paving(),(Hh//128+1,W//128+1,1))[:Hh,:W].astype(float)@[.3,.59,.11]; lv=np.interp(pav,(pav.min(),pav.max()),(0,4.4)); o[floor,:3]=np.array(DK)[np.clip(np.round(lv+.9+(B-.5)*.3).astype(int),1,5)][floor]
    wall=(Y<wl)&(Y>=30)&(np.abs(X-cx)<330); bricks(o,wall,3,DK,19,10); 
    for x0,x1 in((-1,86),(W-86,W+1)): m=(X>=x0)&(X<x1)&(Y>=30)&(Y<560); bricks(o,m,x0+5,[DK[0],DK[0],DK[1],DK[1],DK[2],DK[3]],19,10)
    ar=lambda q:((np.abs(X-cx+.5)<92+q)&(Y>=130)&(Y<wl))|((np.hypot(X-cx+.5,Y-130)<92+q)&(Y<130)); o[ar(16)&wall,:3]=DK[4]; o[ar(16)&wall&((np.degrees(np.arctan2(Y-130,X-cx))%14<1.4)&(Y<130)|(Y>=130)&(Y%15<1)),:3]=DK[2]; e=ar(16)&~np.roll(ar(16),1,0)&wall; o[e,:3]=DK[5]; o[ar(2)&wall,:3]=DK[0]; n=ar(0)&wall; bricks(o,n,8,[DK[0],DK[0],DK[1],DK[2],DK[2],DK[3]],15,8)
    for r_,c in((70,DK[4]),(66,DK[2]),(48,DK[4]),(45,DK[2])): m=n&(np.abs(np.hypot(X-cx+.5,Y-132)-r_)<1.6); o[m,:3]=c
    for a in np.linspace(0,2*math.pi,13)[:-1]: x,y=cx+math.cos(a)*57,132+math.sin(a)*57; m=np.abs(X-x)+np.abs(Y-y)<5; o[m&n,:3]=STAR[2]
    for sx in(-1,1):
        for dx in(150,250):                                                  # columns with smaller arches between them
            x=int(cx+sx*dx); rect(o,x-13,60,x+13,wl+6,DK[3]); rect(o,x-13,60,x-8,wl+6,DK[5]); rect(o,x+8,60,x+13,wl+6,DK[1]); [rect(o,x-13,y,x+13,y+1,DK[2]) for y in range(84,wl,24)]; rect(o,x-18,52,x+18,62,DK[4]); rect(o,x-18,52,x+18,54,DK[5]); rect(o,x-18,wl-4,x+18,wl+8,DK[4]); rect(o,x-18,wl-4,x+18,wl-2,DK[5]); rect(o,x-18,wl+6,x+18,wl+8,DK[0])
        x=int(cx+sx*200); m=((np.abs(X-x)<30)&(Y>=128)&(Y<wl))|((np.hypot(X-x,Y-128)<30)&(Y<128)); o[m,:3]=DK[0]; e=ndi.binary_dilation(m,np.ones((3,3)),iterations=4)&~m&wall; o[e,:3]=DK[4]
        b=int(cx+sx*200); [rect(o,b-15+i,74,b-14+i,150-int(abs(i-15)*.8*0)-(i*7)%13,(H('4a2450'),H('6e3466'),H('8c4a7a'))[1+(i%9<2)-(i%7==6)]) for i in range(30)]; rect(o,b-19,70,b+19,75,WOOD[3]); rect(o,b-19,70,b+19,71,WOOD[4]); m=(np.abs(X-b)+np.abs(Y-106)<11)&(np.abs(X-b)+np.abs(Y-106)>7); o[m,:3]=STAR[2]
    k=np.clip(1-(Y-wl)/26.,0,1); sh=floor&(k>B); o[sh,:3]=(o[sh,:3]*.55).astype(np.uint8)
    # three steps and the altar
    for i,(w_,y) in enumerate(((168,392),(136,376),(106,360))): rect(o,cx-w_,y-22,cx+w_,y,DK[4]); rect(o,cx-w_,y-22,cx+w_,y-20,DK[5]); rect(o,cx-w_,y-6,cx+w_,y,DK[2]); rect(o,cx-w_,y-1,cx+w_,y,DK[0]); [rect(o,x,y-20,x+1,y-6,DK[3]) for x in range(int(cx-w_+14+i*9),int(cx+w_),31)]
    rect(o,cx-52,292,cx+52,346,DK[3]); rect(o,cx-52,292,cx-46,346,DK[5]); rect(o,cx+44,292,cx+52,346,DK[1]); rect(o,cx-60,284,cx+60,298,DK[5]); rect(o,cx-60,284,cx+60,287,H('8ea6d4')); rect(o,cx-60,296,cx+60,298,DK[2]); rect(o,cx-58,340,cx+58,348,DK[4]); [rect(o,cx+a*22-5,308,cx+a*22+5,330,DK[2]) or rect(o,cx+a*22-3,311,cx+a*22+3,327,STAR[1]) for a in(-1,0,1)]
    c_=lambda x,y,h:(rect(o,x-5,y-h,x+5,y,H('2a7a8c')),rect(o,x-5,y-h,x-2,y,H('56c0c4')),rect(o,x-1,y-h-9,x+2,y-h,TEAL[2]),rect(o,x,y-h-6,x+1,y-h,TEAL[3]))
    L=[]
    for x,y,h in((-150,356,30),(-128,362,18),(-172,362,14),(148,356,26),(170,362,16),(126,362,12),(-262,300,26),(262,300,26),(-240,470,20),(236,476,26),(-262,478,12)): c_(int(cx+x),y,h); L.append((cx+x,y-h-4))
    z=o[...,:3].astype(float); lit=np.zeros((Hh,W)); lit=np.maximum(lit,np.clip(1-np.hypot(X-cx,(Y-250)*1.05)/330.,0,1)*(1-black)); 
    for x,y in L: lit=np.maximum(lit,np.clip(1-np.hypot(X-x,(Y-y-8)*1.1)/70.,0,1)*.8*(1-black*.8))
    k=np.floor(np.clip(.30+lit*.95,0,1.15)*7+(B-.5)*.8)/7*(1-black*.55); z*=k[...,None]
    for x,y in L: g=np.floor(np.clip(1-np.hypot(X-x,Y-y)/44.,0,1)*4+B*.9)/4*(1-black*.8); z+=np.array((60,200,190.))*(g*.42)[...,None]
    if ray: m=(np.abs(X-cx)<13)&(Y<262); g=np.floor(np.clip(1-np.abs(X-cx)/13.,0,1)*3+B*.8)/3*(1-black); z+=np.array((130,80,220.))*(g*.55*m)[...,None]
    r=rnd(6)
    for _ in range(90): x,y=int(cx+r.normal()*130),r.randint(60,480); z[y:y+2,x:x+1]=(200,160,255) if r.rand()<.6 else (140,240,225)
    o[...,:3]=np.clip(z,0,255).astype(np.uint8); return o
def person(big,o,x,y,flip=False): h,w=o.shape[:2]; o=o[:,::-1] if flip else o; X,Y=int(x),int(y); yy,xx=np.mgrid[Y-6:Y+7,X-17:X+18]; m=((xx-X)/17.)**2+((yy-Y)/6.)**2<1; big[Y-6:Y+7,X-17:X+18][m]=(big[Y-6:Y+7,X-17:X+18][m]*.6).astype(np.uint8); z=big[Y-h+4:Y+4,X-w//2:X-w//2+w]; a=o[...,3]>0; z[a]=o[a][:,:3]
def view(o,x,y): b=np.repeat(np.repeat(o[...,:3],2,0),2,1).copy(); return b
ME=HF.frames('player_wanderer')
def story():
    """five pictures of the film: the room, your hand, it goes black, nothing, the sky"""
    I=[]; V=lambda b,cx,cy,k=1.:(lambda w,h:np.array(Image.fromarray(b[int(cy-h/2):int(cy+h/2),int(cx-w/2):int(cx+w/2)]).resize((640,360),0)))(int(640/k),int(360/k)); cx=W
    o=room(); purple(o,W/2,236); b=view(o,0,0); person(b,ME['idle_up'][0],cx,860); I.append(V(b,cx,640,.62)); 
    o=room(); purple(o,W/2,236,26,.5); b=view(o,0,0); person(b,ME['idle_up'][1],cx,668); I.append(V(b,cx,582,1.15))
    o=room(.6); purple(o,W/2,236,26,.9,.8); b=view(o,0,0); person(b,ME['idle_up'][1],cx,668); I.append(V(b,cx,582,1.15))
    o=np.zeros((360,640,3),np.float32); o[:]=(5,3,14); r=rnd(2); [SF.star(o,r.randint(640),r.randint(360),6 if r.rand()<.1 else 2,(200,170,255),.7) for _ in range(26)]; SF.me(o,320,220,'down',0.,False); I.append(np.clip(o,0,255).astype(np.uint8))
    o=SF.BG.copy(); SF.boss(o,SF.CALM(0.),318,230,0,1.2,a=1.,mirror=.2); SF.me(o,320,322,'up',0.,False); I.append(np.clip(o,0,255).astype(np.uint8)); return I
if __name__=='__main__':
    o=room(); purple(o,W/2,236); b=view(o,0,0); person(b,ME['idle_up'][0],W,900); Image.fromarray(b).save('/home/claude/v/h3.png'); Image.fromarray(b).resize((1248,864)).save('/tmp/k4/h3s.png'); I=story(); q=np.zeros((2*364,3*644,3),np.uint8); [q.__setitem__((slice(i//3*364,i//3*364+360),slice(i%3*644,i%3*644+640)),a) for i,a in enumerate(I)]; Image.fromarray(q).save('/tmp/k4/h3f.png')
