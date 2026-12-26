"""Vargun the Warden, first boss (level 1, third place). Second biggest of the ogre clan: the body of the Palace Ogre with violet skin,
fur mantle, beard and horns painted over the three base pictures, and his own moves. He carries the Green Stone Greatsword.
Usage: python build_warden.py      writes Game/assets/characters/enemies/warden"""
from paths import *
import sys, pickle, math
from px import *
B16=16
H_=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
R_=lambda *h:[H_(x) for x in h]
SKIN=R_('443f70','615c98','837ebe','aaa5e0','cdc9f4'); LEA=R_('2b2030','49323e','6c4850','95685e'); RED=R_('4a1f36','74304a','a2445a','c4646c'); FUR=R_('83768f','b1a4b8','d9d0da','f6f1f0'); HAIR=R_('231c38','392f56','544877'); HORN=R_('9a7f70','d6bf9a','f4e6c4'); GOLD=R_('9a6238','e0a94e','ffe08a')
def pic(D,v):
    import build_ogres as B
    i,m,rgb,L=B.simplify('ogre_palace_'+v,15); P=type('P',(),dict(rgb=rgb,L=L)); return down(i.astype(np.int32),m,B16,P,.46)
def paint(a,v):
    a=a.copy(); h,w=a.shape[:2]; r=np.random.RandomState({'down':3,'right':5,'up':7}[v]); L=lab(a[...,:3])[...,0]; c=a[...,:3].astype(int); on=a[...,3]>0; olive=on&(c[...,1]>=c[...,2]+8)&(c[...,0]-c[...,1]<40); yy,xx=np.mgrid[0:h,0:w]
    keep=(yy<8)&(((c[...,0]>200)&(c[...,2]<110)&(c[...,1]>150))|(L<14))      # eyes, brows, mouth
    cloth=olive&(yy>=26)&(((xx>=13)&(xx<=24)) if v!='right' else ((xx>=14)|(xx<=7))); skin=olive&~cloth&~keep; rest=on&~olive&~keep
    def put(m,ramp,t):
        for k,col in enumerate(ramp): a[m&(np.digitize(L,t)==k)]=(*col,255)
    put(skin,SKIN,(33,46,58,70)); put(cloth,RED,(33,42,52)); put(rest&(yy>=13),LEA,(22,34,48)); put(rest&(yy<13),LEA,(22,34,48))
    white=on&(yy<6)&(L>62)&~keep&~olive; a[white]=(*HAIR[1],255); a[white&(yy<2)]=(*HAIR[2],255)
    def s(y,x,t,R): 
        for k,ch in enumerate(t):
            if ch!='.' and 0<=y<h and 0<=x+k<w: a[y,x+k]=(*R[int(ch)],255)
    def fur(x0,x1,top,bot,skip=()):
        for x in range(x0,x1+1):
            t=int(round(top(x))); b=int(round(bot(x)))+[0,2,1,3,0,1][(x*5)%6]
            for y in range(t,b+1):
                if skip and skip[0]<=x<=skip[1] and y<skip[2]: continue
                k=3 if y<=t+1 else 2; n=(x*7+y*5)%11
                if n in(2,7): k-=1
                if y>=b-1: k=1
                if y==b: k=0
                a[y,x]=(*FUR[max(0,k)],255)
    if v=='down':
        a[14:21,10:27]=(*SKIN[2],255)                                             # bare chest
        for y in range(14,21): a[y,10]=(*SKIN[0],255); a[y,26]=(*SKIN[0],255); a[y,11]=(*SKIN[1],255); a[y,25]=(*SKIN[1],255)
        s(14,13,'3333',SKIN); s(14,20,'3333',SKIN); s(15,12,'33333',SKIN); s(15,20,'33333',SKIN); s(16,13,'2222',SKIN); s(17,13,'11111.11111',SKIN); s(19,16,'1.1.1',SKIN); s(18,18,'1',SKIN); s(20,16,'1.1.1',SKIN)
        for k in range(9): s(13+k,11+int(k*1.5),'12',LEA); s(13+k,24-int(k*1.5),'21',LEA)
        s(17,17,'121',GOLD); s(18,17,'010',GOLD); s(21,10,'22222222222222222'[:17],LEA); s(22,10,'11111112221111111',LEA); s(23,10,'0'*17,LEA); s(21,16,'01210',GOLD); s(22,16,'12221',GOLD); s(23,17,'010',GOLD)
        fur(3,32,lambda x:5.2+((x-17.5)/14.5)**2*4.6,lambda x:10.5+abs(x-17.5)*.10,(14,22,8)); 
        for y,x,t in((5,13,'01'),(5,22,'10'),(6,13,'011'),(6,21,'110'),(7,14,'012111210'[:9]),(8,14,'0121121210'),(9,14,'0112121110'),(10,15,'01121210'),(11,15,'01112110'),(12,16,'011210'),(13,16,'01110'),(14,17,'0110'),(15,18,'01')): s(y,x,t,HAIR)
        for y,x,t in((0,11,'2'),(1,11,'21'),(2,12,'21'),(3,12,'11'),(4,13,'0'),(0,25,'2'),(1,24,'12'),(2,23,'12'),(3,23,'11'),(4,23,'0')): s(y,x,t,HORN)
    elif v=='right':
        a[14:20,14:21]=(*SKIN[2],255); a[14:20,19:21]=(*SKIN[3],255); s(17,15,'11111',SKIN); s(19,16,'111',SKIN)
        for k in range(6): s(14+k,14+k,'12',LEA)
        s(21,13,'22222222',LEA); s(22,13,'11111111',LEA); s(23,13,'00000000',LEA); s(21,18,'12',GOLD); s(22,18,'12',GOLD)
        fur(1,17,lambda x:5.5+((x-8.5)/8.5)**2*3.6,lambda x:12.2 if x<14 else 9)
        for y,x,t in((4,8,'11'),(5,9,'0111'),(6,12,'0111'),(7,13,'01121'),(8,13,'011211'),(9,14,'012110'),(10,15,'01121'),(11,16,'0111'),(12,17,'011'),(13,18,'01')): s(y,x,t,HAIR)
        for y,x,t in((0,14,'2'),(1,12,'121'),(2,11,'011'),(3,11,'0')): s(y,x,t,HORN)
    else:
        fur(3,32,lambda x:5.2+((x-18)/14.5)**2*4.6,lambda x:20-abs(x-18)*.62); 
        for y in(9,13,17):
            for x in range(8,29,5): 
                if a[y,x,3]: s(y,x,'11',FUR); s(y+1,x+1,'0',FUR)
        for y,x,t in((4,14,'011121110'),(5,14,'011211110'),(6,15,'0112110'),(7,16,'01110'),(8,17,'010')): s(y,x,t,HAIR)
        for y,x,t in((0,12,'2'),(1,12,'21'),(2,13,'21'),(3,13,'1'),(0,25,'2'),(1,24,'12'),(2,23,'12'),(3,23,'1')): s(y,x,t,HORN)
    return a
def entry(a):
    m=a[...,3]>0; pal,inv=np.unique(a[m][:,:3],axis=0,return_inverse=True); i=np.zeros(m.shape,np.int32); i[m]=inv.ravel(); up=lambda q:np.repeat(np.repeat(q,B16,0),B16,1); pal=pal.astype(np.uint8); return up(i).astype(np.uint8),up(m),pal,to_labc(pal.astype(np.float32))
def moves(B):
    P,seq,mix,st=B.P,B.seq,B.mix,B.st; g=B.gorath(); p=B.palace(); m={}
    m['idle']=B.idle(8,3,.6,2); m['walk']=B.walk(10,8,8,4,4,22,36)
    # a wide cut with the sword arm, back again, and both hands into the ground
    m['cut']=(seq(14,{0:P(),4:P(R=(96,30,1,1,0),L=(10,60,.95,1,0),lean=-8,bx=-4,sq=.94),5:P(R=(102,30,1,1,0),L=(10,60,.95,1,0),lean=-9,bx=-4,sq=.92),7:P(R=(-30,20,1.05,1.2,0),L=(40,30,1,1,0),lean=9,bx=4,by=4),9:P(R=(-34,20,1.05,1.2,0),L=(40,30,1,1,0),lean=8,bx=4,by=4),13:P()}),
              seq(14,{0:P(),4:P(N=(-80,20,1,1,0),F=(30,60,1,1,0),lean=9,bx=-4,**st(10,14)),5:P(N=(-88,20,1,1,0),F=(30,60,1,1,0),lean=10,bx=-4,**st(12,14)),7:P(N=(80,0,1.08,1.15,0),F=(-20,30,1,1,0),lean=-12,bx=8,**st(24,20)),9:P(N=(70,0,1.08,1.15,0),F=(-20,30,1,1,0),lean=-11,bx=8,**st(24,20)),13:P()}))
    m['slam']=g['fissure']; m['roar']=g['roar']; m['hurt']=p['hurt']; m['down']=p['down']
    return m
if __name__=='__main__':
    import figs, build_figs as BF
    D={}
    for v in('down','right','up'): i,mm,p=figs.cut('ogre_palace_'+v); D['ogre_palace_'+v]=(i,mm,p.rgb,p.L)
    pickle.dump(D,open(CUT+'/D.pkl','wb')); BF.D=D
    import build_ogres as B
    from rigs import R
    N={v:paint(pic(D,v),v) for v in D and('down','right','up')}
    for v,a in N.items():
        n='warden_'+v; D[n]=entry(a); R[n]=dict(R['ogre_palace_'+v]); B.J[n]={k:q for k,q in B.J['ogre_palace_'+v].items() if k in 'LRN'}
    if 'show' in sys.argv:
        W=np.zeros((50,100,4),np.uint8); W[:]=(86,127,96,255); x=1
        for a in N.values(): k=a[...,3]>0; W[1:49,x:x+a.shape[1]][k]=a[k]; x+=a.shape[1]+2
        Image.fromarray(W).resize((1500,750),0).save('/tmp/wd/new.png'); sys.exit()
    B.D=D; B.simplify=lambda n,k:D[n]; B.CFG={'warden':(None,15,(44,52))}; fn=moves(B); pad=(60,52); res=[]; idx=[]
    for d in('down','right','up'):
        for name,(fr,sd) in fn.items():
            for q in(sd if d=='right' else fr): res.append(B.job((f'warden_{d}',15,pad,q))); idx.append((name,d))
    hh=max(r[0].shape[0]-r[2][1] for r in res); up=max(r[2][1] for r in res); hw=max(max(r[2][0],r[0].shape[1]-r[2][0]) for r in res); frames,anch={},{}
    for(key,(im,an,ft,sz)) in zip(idx,res):
        c=np.zeros((int(up+hh)+1,int(hw*2)+4,4),np.uint8); y=int(round(up-ft[1])); x=int(round(hw+1-ft[0])); c[y:y+im.shape[0],x:x+im.shape[1]]=im; frames.setdefault(key,[]).append(c); anch.setdefault(key,[]).append(an)
    B.FALL['warden']=9; size=(max(r[3][0] for r in res),max(r[3][1] for r in res)); print(B.pack('warden',frames,B.LOOPS,B.FPS,anch,(hw+1,up),size,f'{GAME}/assets/characters/enemies/warden',B.CH)[1:3])
