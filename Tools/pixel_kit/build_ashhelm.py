"""The helmet of the Ashbound Warrior for the traveler, and the old wanderer himself (the traveler's face, a hundred years of beard, the same armor).
helm(picture,view) puts the helmet on any picture of the player."""
from build_drop_armor import *
FIT=(.80,.80)                                            # how close it sits: 1 = the first, too big helmet
def helm(a,view,down=False,glow=1.):
    f=F_(a,view,down); z=a.copy(); hx,ny,side,d=f.hx,f.ny,f.side,f.d; t=f.top; fx,fy=FIT; bx_=hx+(d*1.2 if side else 0); q_=lambda x,y:(bx_+(x-bx_)*fx,t+17.+(y-t-17.)*fy); M=lambda p:f.M([q_(*v) for v in p]); Ln=lambda p,q,b=None:f.Ln([q_(*v) for v in p],q,b); El=lambda x,y,a_,b_:f.El(*q_(x,y),a_,b_)
    z[f.on&(f.Y<ny-1)&(np.abs(f.X-hx)<13)]=0
    cy=t+9.; EM_=EM if glow else [CH[1]]*4
    if side:
        for i,(P,k) in enumerate(((((1,-8.8),(-4,-10),(-10.4,-9.4),(-8.4,-5),(-5,-2)),2),(((-3,-4.8),(-8,-4.8),(-12,-2.8),(-8.4,.4),(-5,2)),1),(((-3,-1),(-7.4,1),(-10,4),(-6.4,5),(-4,5)),1))): m=M([(hx+d*x,cy+y) for x,y in P]); solid(z,m,CH,k+1)
        m=M([(hx+d*x,cy+y) for x,y in((-6.4,-3),(-4.4,-7),(0,-8.6),(4,-7),(6.4,-3),(7.2,.6),(6.6,5),(4.4,8),(-1,8),(-5.6,5.6),(-7,1))]); solid(z,m,CH,3,1,3); lt=((f.X-hx)*.7+(f.Y-cy))<-5; ink(z,m&lt,CH[4]); ink(z,m&~np.roll(m,1,0),CH[5])
        ink(z,M([(hx+d*1.4,cy-1.6),(hx+d*7,cy-1.6),(hx+d*7,cy+.4),(hx+d*1.4,cy+.4)])&m,CH[0]); ink(z,M([(hx+d*5,cy-1.6),(hx+d*7,cy-1.6),(hx+d*6.8,cy+6),(hx+d*5,cy+6)])&m,CH[0])
        ink(z,M([(hx+d*2.4,cy-1.2),(hx+d*6.6,cy-1.2),(hx+d*6.6,cy-.2),(hx+d*2.4,cy-.2)])&m,EM_[2]); ink(z,El(hx+d*5.4,cy-.8,.9,.7)&m,EM_[3]); ink(z,Ln([(hx+d*5.8,cy+1),(hx+d*5.6,cy+4.6)],1.)&m,EM_[1]); ink(z,Ln([(hx-d*2.6,cy-6),(hx-d*3.2,cy+6)],1.)&m,CH[1])
    else:
        up=view=='up'
        for s in(-1,1):
            for P,k in((((2.4,-8),(4.4,-11.2 if s<0 else -9.6),(6.8,-9.4 if s<0 else -7.8),(6.8,-4)),3),(((5,-5.4),(9,-5.6),(8.6,-2),(6.6,0)),2),(((5.6,-.6),(8.6,.2),(7.8,3.4),(6,4)),1)): solid(z,M([(hx+s*x,cy+y) for x,y in P]),CH,k-(s>0))
        m=M([(hx+x,cy+y) for x,y in((-7,-2),(-6,-6),(-2.6,-8.8),(2.6,-8.8),(6,-6),(7,-2),(6.8,3),(5,6.6),(2,8.2),(-2,8.2),(-5,6.6),(-6.8,3))]); solid(z,m,CH,3 if not up else 2,1,3); ink(z,m&(((f.X-hx)*.8+(f.Y-cy))<-6.4),CH[4]); ink(z,m&~np.roll(m,1,0),CH[5]); ri=M([(hx-1.2,cy-11.4),(hx+1.2,cy-11.4),(hx+1.2,cy-(2 if not up else -6)),(hx-1.2,cy-(2 if not up else -6))]); ink(z,ri,CH[3]); ink(z,ri&~np.roll(ri,1,1),CH[5])
        if up: [ink(z,Ln([(hx-5,cy+y),(hx,cy+y+1.6),(hx+5,cy+y)],1.)&m,CH[1]) for y in(-1,3)]
        else:
            ink(z,M([(hx-5.4,cy-2),(hx+5.4,cy-2),(hx+5,cy+.8),(hx+1.4,cy+1.6),(hx+1.4,cy+7),(hx-1.4,cy+7),(hx-1.4,cy+1.6),(hx-5,cy+.8)])&m,CH[0])
            for s in(-1,1): ink(z,Ln([(hx+s*4.6,cy-1.4),(hx+s*1.6,cy+.2)],1.2)&m,EM_[2]); ink(z,El(hx+s*2.6,cy-.4,.8,.7)&m,EM_[3])
            ink(z,Ln([(hx-.2,cy+1),(hx-.2,cy+5.4)],1.)&m,EM_[1]); ink(z,Ln([(hx+4,cy-6),(hx+3,cy-4),(hx+4.6,cy-2.8)],1.)&m,EM_[1])
    return z
HA=C('4d4356','857a8c','a99cab','ccc2c4','e2dad8')
def beard(a,view):
    """a hundred years without a mirror"""
    f=F_(a,view,False); z=a.copy(); hx,ny,d,side=f.hx,f.ny,f.d,f.side; t=f.top; M=f.M
    if view=='up': m=M([(hx-6,t+12),(hx+6,t+12),(hx+5,t+18),(hx+1,t+21),(hx-4,t+19)]); cloth_(z,m,HA,2,hx,1,4); return z
    if side: m=M([(hx+d*1.6,t+13.4),(hx+d*6.6,t+13),(hx+d*6,t+16),(hx+d*4,t+18.6),(hx+d*1.6,t+17)]); b=M([(hx-d*6,t+10),(hx-d*2,t+11),(hx-d*2.4,t+16),(hx-d*4,t+18),(hx-d*6.6,t+16)]); cloth_(z,b,HA,2,hx,1,4); cloth_(z,m,HA,3,hx,1,3); return z
    for s in(-1,1): m=M([(hx+s*4,t+10),(hx+s*7,t+9),(hx+s*7,t+14),(hx+s*5.8,t+17),(hx+s*4.4,t+15)]); cloth_(z,m,HA,2,hx,1,3)
    m=M([(hx-4.4,t+13),(hx-1.6,t+13.6),(hx+1.6,t+13.6),(hx+4.4,t+13),(hx+3.4,t+16),(hx+.4,t+19.4),(hx-2.6,t+17)]); cloth_(z,m,HA,3,hx,1,3); ink(z,M([(hx-1.4,t+14.2),(hx+1.4,t+14.2),(hx+1,t+15),(hx-1,t+15)]),HA[1]); return z
def frame_(s,j,n,f): y=list(j['anchors']).index(n)*64; return s[y:y+64,f*64:f*64+64].copy()
def sitting(a,mend=False):
    """a = idle_down. On the ground with his back against the rock, one knee up, one hand on the wound that never closed"""
    f=F_(a,'down',False); a=beard(a,'down'); by=int(f.by); hx=f.hx; bx=f.bx; o=cv(64,64); dy=16; top=a.copy(); top[by+3:]=0; far=(np.abs(f.X-bx)>8)&(f.Y>f.ny+8); top[far]=0
    g=F_(a,'down',False); M,Ln,El=f.M,f.Ln,f.El; B=by+dy; m=M([(bx-9,B-13),(bx-12,B+3),(bx-14,B+12),(bx-6,B+9),(bx+6,B+9),(bx+15,B+12),(bx+12,B+2),(bx+9,B-13)]); cloth_(o,m,RO,1,bx,1,4)                # cape he sits on
    z=np.zeros_like(top); z[dy:]=top[:-dy]; over(o,z)
    lg=M([(bx-1,B+1),(bx-7,B),(bx-9,B-6),(bx-6.6,B-9),(bx-3,B-7),(bx-1,B-1)]); solid(o,lg,CH,2,1,2); sh=M([(bx-9.4,B-6),(bx-5,B-7),(bx-5,B+7),(bx-9,B+7)]); solid(o,sh,CH,3,2,4); bt=M([(bx-10,B+7),(bx-4.6,B+7),(bx-4,B+11.4),(bx-10.6,B+11.4)]); solid(o,bt,CH,2,1); ink(o,M([(bx-9,B-7.6),(bx-5,B-8),(bx-5,B-5),(bx-9,B-4.6)]),CH[4])
    l2=M([(bx+.6,B+.6),(bx+6.6,B-.6),(bx+11,B+7),(bx+7,B+10),(bx+1.4,B+5)]); solid(o,l2,CH,2,1,6); b2=M([(bx+7,B+5),(bx+12.4,B+4.6),(bx+13.6,B+11.4),(bx+7,B+11.4)]); solid(o,b2,CH,3,2); ink(o,M([(bx+8.4,B+7),(bx+12,B+7),(bx+12,B+10),(bx+8.4,B+10)]),CH[1])
    sk=C('8a5a56','c99a86','e6c3a8')
    ar=Ln([(bx-8.4,B-14),(bx-10.4,B-7),(bx-7,B-9.4)],3.4); solid(o,ar,CH,2); ink(o,El(bx-7,B-9.6,1.8,1.6),sk[2]); ink(o,El(bx-7,B-8.8,1.6,.7),sk[1])                   # hand on the knee
    w=M([(bx-5.6,B-5.6),(bx+6,B-6),(bx+6,B-2.4),(bx-5.6,B-2)]); ink(o,w,HA[3]); ink(o,w&(f.Y%2==0),HA[2]); 
    if not mend: ink(o,El(bx+2,B-4,2.2,1.6),EM[0]); ink(o,El(bx+2,B-4,1.2,.9),EM[1])
    a2=Ln([(bx+8,B-13),(bx+10,B-7),(bx+4.4,B-4)],3.4); solid(o,a2,CH,3); ink(o,El(bx+3.4,B-4,2.1,1.7),sk[2]); ink(o,El(bx+3.4,B-3.2,1.8,.7),sk[1]); return o
if __name__=='__main__':
    s=np.array(Image.open(f'{G}/player_ashbound/player.png').convert('RGBA')); j=json.load(open(f'{G}/player_ashbound/player.json')); V=('down','right','up','left')
    L=[helm(frame_(s,j,'idle_'+v,0),v) for v in V]+[helm(frame_(s,j,'run_right',2),'right'),helm(frame_(s,j,'attack_down',1),'down')]+[beard(frame_(s,j,'idle_'+v,0),v) for v in V]+[sitting(frame_(s,j,'idle_down',0)),sitting(frame_(s,j,'idle_down',0),True)]
    z=6; o=Image.new('RGBA',(64*z*6,64*z*2),(74,62,98,255))
    for i,a in enumerate(L): q=Image.fromarray(a).resize((64*z,64*z),0); o.alpha_composite(q,((i%6)*64*z,(i//6)*64*z))
    o.convert('RGB').save('/tmp/wd/w.png')
