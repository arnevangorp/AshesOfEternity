"""Morr, the one who keeps the King's chair warm: mini boss of the horned fortress (level 3, place 2). The body of the Ogre Brute with green skin,
an old fur, a red cloth and a tired face painted over the three base pictures. His crown is a picture of its own, it falls off during the fight.
Usage: python build_keeper.py      writes Game/assets/characters/enemies/throne_keeper and Game/assets/effects/fx_crown.png"""
from paths import *
import sys, pickle, math
from px import *
from build_warden import H_, R_
B16=16; GRN=R_('2f4a44','4a6e50','6f9258','9ab56c','c6d392'); LEA=R_('2b2030','4a3140','6e4a4c','94665a'); RED=R_('4a1f36','74304a','a2445a','c4646c'); FUR=R_('5a4652','84695f','b0927a','d8bf9c'); GRY=R_('5d566e','8f889c','c4bdc8'); GOLD=R_('9a6238','e0a94e','ffe08a')
def pic(D,v):
    import build_ogres as B
    i,m,rgb,L=B.simplify('ogre_brute_'+v,15); P=type('P',(),dict(rgb=rgb,L=L)); return down(i.astype(np.int32),m,B16,P,.46)
def paint(a,v):
    a=a.copy(); h,w=a.shape[:2]; L=lab(a[...,:3])[...,0]; c=a[...,:3].astype(int); on=a[...,3]>0; yy,xx=np.mgrid[0:h,0:w]; olive=on&(c[...,1]>=c[...,2]+8)&(c[...,0]-c[...,1]<40); keep=(yy<7)&(L<14)
    span=(xx>=10)&(xx<=18) if v!='right' else ((xx>=5)&(xx<=11))|(xx>=14); cloth=olive&(yy>=24)&span; skin=olive&~cloth&~keep; rest=on&~olive&~keep
    def put(m,R,t):
        for k,col in enumerate(R): a[m&(np.digitize(L,t)==k)]=(*col,255)
    put(skin,GRN,(36,50,62,72)); put(cloth,RED,(36,46,56)); put(rest,LEA,(24,36,50))
    pads=rest&(yy>=6)&(yy<18)&((xx<11) if v!='up' else (xx>19)); put(pads,GRN,(20,32,48,66))                    # no armour left on the shoulder: bare arms
    cuffs=rest&(yy>=17)&(yy<25)&((xx<7)|(xx>w-8)) if v!='right' else rest&(yy>=17)&(yy<25)&(xx>12); put(cuffs,GOLD,(26,48)); 
    def s(y,x,t,R):
        for k,ch in enumerate(t):
            if ch!='.' and 0<=y<h and 0<=x+k<w: a[y,x+k]=(*R[int(ch)],255)
    def fur(x0,x1,top,bot,skip=None):
        for x in range(x0,x1+1):
            t=int(round(top(x))); b=int(round(bot(x)))+[0,2,1,2,0,1][(x*5)%6]
            for y in range(t,b+1):
                if skip and skip[0]<=x<=skip[1] and y<skip[2]: continue
                n=(x*7+y*5)%11; k=3 if y<=t else 2; k-=(n in(2,7)); k=1 if y>=b-1 else k; k=0 if y==b else k; a[y,x]=(*FUR[max(0,k)],255)
    if v=='down':
        for y in range(11,23): x0,x1=9-(y>15),18+(y>14)+(y>16); a[y,x0:x1+1]=(*GRN[2],255); a[y,x0]=(*GRN[0],255); a[y,x1]=(*GRN[0],255); a[y,x0+1]=(*GRN[1],255); a[y,x1-1]=(*GRN[1],255)
        for y,x,t in((12,11,'33'),(12,16,'33'),(13,10,'2333'),(13,15,'3332'),(14,11,'111..111'),(16,11,'3333333'),(17,10,'33343333'),(18,10,'33444333'),(19,11,'333333'),(20,14,'0'),(21,10,'1222222221')): s(y,x,t,GRN)
        s(22,9,'2222222222',LEA); s(23,9,'0011111100',LEA); s(22,13,'121',GOLD); s(23,13,'010',GOLD)
        fur(3,25,lambda x:5.6+((x-14)/11)**2*3.4,lambda x:9.4+abs(x-14)*.10,(11,17,8))
        for y in range(0,3): s(y,11,'',GRN)
        a[0:3][on[0:3]]=(*GRN[3],255); s(2,11,'',GRN); s(0,13,'344',GRN); s(1,11,'0333443',GRN); s(1,17,'0',GRN); s(3,10,'1',GRY); s(4,11,'1',GRY); s(3,18,'1',GRY); s(4,17,'11',GRY); s(2,11,'1',GRN); s(2,17,'2',GRN)
        s(6,12,'11211',GRY); s(7,12,'12221',GRY); s(8,13,'121',GRY); s(9,13,'111',GRY); s(10,14,'0',GRY)
    elif v=='right':
        for y in range(11,23): x0,x1=5,12+(y>14)+(y>16); a[y,x0:x1+1]=(*GRN[2],255); a[y,x1]=(*GRN[1],255); a[y,x0]=(*GRN[1],255)
        s(16,8,'33333',GRN); s(17,8,'334433',GRN); s(18,8,'33443',GRN); s(22,5,'222222222',LEA); s(23,5,'001111100',LEA); s(22,12,'12',GOLD)
        base=np.load('/tmp/wd/b_right.npy') if 0 else None
        fur(1,14,lambda x:5.4+((x-8)/8)**2*2.6,lambda x:10.6 if x<12 else 8.4)
        a[0:3][on[0:3]]=(*GRN[3],255); s(0,10,'344',GRN); s(1,8,'23344',GRN); s(3,5,'11',GRY); s(3,7,'22',GRN); s(4,7,'112',GRY); s(3,9,'2',GRN); s(6,12,'121',GRY); s(7,13,'11',GRY); s(8,13,'1',GRY)
    else:
        for y in range(18,23): a[y,10:20]=(*LEA[2 if y!=22 else 0],255)
        fur(3,26,lambda x:5.6+((x-15)/11)**2*3.4,lambda x:17-abs(x-15)*.62)
        a[0:3][on[0:3]]=(*GRN[3],255); s(3,12,'11222211',GRY); s(4,12,'01111110',GRY); s(0,14,'443',GRN); s(1,13,'34433',GRN)
    EYE=(240,206,120,255)
    if v=='down': a[3,12]=a[3,16]=EYE; a[3,13]=a[3,15]=(*GRN[1],255); a[3,14]=(*GRN[3],255); a[2,12]=a[2,16]=(*GRN[0],255); a[4,12:17]=(*GRN[2],255)
    if v=='right': a[3,13]=EYE; a[2,13]=(*GRN[0],255); a[3,12]=(*GRN[1],255)
    return a
def entry(a):
    m=a[...,3]>0; pal,inv=np.unique(a[m][:,:3],axis=0,return_inverse=True); i=np.zeros(m.shape,np.int32); i[m]=inv.ravel(); up=lambda q:np.repeat(np.repeat(q,B16,0),B16,1); pal=pal.astype(np.uint8); return up(i).astype(np.uint8),up(m),pal,to_labc(pal.astype(np.float32))
def crown():
    o=np.zeros((9,16,4),np.uint8); R=['..1..........1..','.12.....2....12.','.12....122...12.','.122..12221.122.','.1222122222122..','.12222222222221.','.10011001100110.','.12222222222221.','..000000000000..']; C=dict(zip('012',GOLD))
    for y,r in enumerate(R):
        for x,ch in enumerate(r):
            if ch!='.': o[y,x]=(*C[ch],255)
    for x in(4,8,11): o[7,x]=(*RED[2],255)
    return o
def moves(B):
    P,seq,mix,st=B.P,B.seq,B.mix,B.st; g=B.gorath(); p=B.brute(); m={}
    m['idle']=B.idle(8,3,1.8,2); m['walk']=p['walk']
    m['cut']=(seq(14,{0:P(),4:P(R=(96,30,1,1,0),L=(10,60,.95,1,0),lean=-8,bx=-4,sq=.94),5:P(R=(102,30,1,1,0),L=(10,60,.95,1,0),lean=-9,bx=-4,sq=.92),7:P(R=(-30,20,1.05,1.2,0),L=(40,30,1,1,0),lean=9,bx=4,by=4),9:P(R=(-34,20,1.05,1.2,0),L=(40,30,1,1,0),lean=8,bx=4,by=4),13:P()}),
              seq(14,{0:P(),4:P(N=(-80,20,1,1,0),F=(30,60,1,1,0),lean=9,bx=-4,**st(10,14)),5:P(N=(-88,20,1,1,0),F=(30,60,1,1,0),lean=10,bx=-4,**st(12,14)),7:P(N=(80,0,1.08,1.15,0),F=(-20,30,1,1,0),lean=-12,bx=8,**st(24,20)),9:P(N=(70,0,1.08,1.15,0),F=(-20,30,1,1,0),lean=-11,bx=8,**st(24,20)),13:P()}))
    m['slam']=g['fissure']; m['roar']=g['roar']; m['spin']=g['spin']; m['leap']=g['leap']; m['land']=g['land']; m['hurt']=p['hurt']; m['down']=p['down']
    sit=[P(sq=.60,wide=5,hy=h_,belly=b_,L=(16,26,1,1,0),R=(16,26,1,1,0),ha=a_) for h_,b_,a_ in((3,0,2),(3,0,2),(2,1,2),(1,2,1),(1,2,1),(2,1,2))]; m['sit']=(sit,sit)
    return m
if __name__=='__main__':
    import figs, build_figs as BF
    D={}
    for v in('down','right','up'): i,mm,p=figs.cut('ogre_brute_'+v); D['ogre_brute_'+v]=(i,mm,p.rgb,p.L)
    BF.D=D
    import build_ogres as B
    from rigs import R
    B.D=D; N={v:paint(pic(D,v),v) for v in('down','right','up')}
    for v,a in N.items(): n='throne_keeper_'+v; D[n]=entry(a); R[n]=dict(R['ogre_brute_'+v]); B.J[n]={k:q for k,q in B.J['ogre_brute_'+v].items() if k in 'LRN'}
    Image.fromarray(np.repeat(np.repeat(crown(),1,0),1,1)).save(f'{GAME}/assets/effects/fx_crown.png')
    if 'show' in sys.argv:
        W=np.zeros((60,120,4),np.uint8); W[:]=(86,127,96,255); x=2
        for v,a in N.items():
            k=a[...,3]>0; W[14:14+a.shape[0],x:x+a.shape[1]][k]=a[k]; q=crown(); k=q[...,3]>0; cx=x+{'down':14,'right':10,'up':16}[v]-8; W[7:16,cx:cx+16][k]=q[k]; x+=a.shape[1]+6
        Image.fromarray(W).resize((1800,900),0).save('/tmp/wd/keeper.png'); sys.exit()
    B.D=D; B.simplify=lambda n,k:D[n]; B.CFG={'throne_keeper':(None,15,(44,52))}; fn=moves(B); pad=(60,52); res=[]; idx=[]
    for d in('down','right','up'):
        for name,(fr,sd) in fn.items():
            for q in(sd if d=='right' else fr): res.append(B.job((f'throne_keeper_{d}',15,pad,q))); idx.append((name,d))
    hh=max(r[0].shape[0]-r[2][1] for r in res); up=max(r[2][1] for r in res); hw=max(max(r[2][0],r[0].shape[1]-r[2][0]) for r in res); frames,anch={},{}
    for(key,(im,an,ft,sz)) in zip(idx,res):
        c=np.zeros((int(up+hh)+1,int(hw*2)+4,4),np.uint8); y=int(round(up-ft[1])); x=int(round(hw+1-ft[0])); c[y:y+im.shape[0],x:x+im.shape[1]]=im; frames.setdefault(key,[]).append(c); anch.setdefault(key,[]).append(an)
    B.FALL['throne_keeper']=8; B.LOOPS=(*B.LOOPS,'sit'); B.FPS['sit']=5; size=(max(r[3][0] for r in res),max(r[3][1] for r in res)); print(B.pack('throne_keeper',frames,B.LOOPS,B.FPS,anch,(hw+1,up),size,f'{GAME}/assets/characters/enemies/throne_keeper',B.CH)[1:3])
