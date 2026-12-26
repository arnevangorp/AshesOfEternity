"""The army that lost a thousand years ago: soldiers who stand, sit and lie on the field of level 3. Same files as the other villagers.
Bodies come from two villagers of the concept art; armour, cloth and poses are painted here. Writes Game/assets/characters/npcs/npc_soldier_*, npc_fallen_*."""
from camp_kit import *
import json, os
N=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','characters','npcs')+'/'
STL=ramp('2e2a48','48456a','6a6a8c','9296b0','bcc0d0'); PLM=ramp('34203f','55305a','7b476c','a3678a'); SKI=ramp('8d5f66','b9877f','dcae9c'); MAI=ramp('2c2840','464260','636082')
def base(n): j=json.load(open(N+f'{n}/{n}.json')); w,h=j['frame']; o=np.array(Image.open(N+f'{n}/{n}.png').convert('RGBA'))[:h,:w].copy(); ys=np.where(o[...,3].any(1))[0]; return o[ys[0]:ys[-1]+1]
def hair(o,rows,c):
    for y in range(rows):
        for x in range(o.shape[1]):
            r,g,b=o[y,x,:3].astype(int)
            if o[y,x,3] and not(r>150 and r-b>22): l=(r*3+g*6+b)/10; o[y,x,:3]=c[2 if l>92 else 1 if l>66 else 0]
def soldier(src='npc_wounded_man',hr=ramp('43303c','6b4844','97695a'),beard=None,seed=1,cloth=True):
    o=base(src); h,w=o.shape[:2]; t=0; hair(o,10,hr); Y,X=grid(o); cx=11.5 if w==24 else 10.5; s0=w/24
    low=(Y>=40)&(o[...,3]>0); l=(o[...,:3]*[.3,.6,.1]).sum(2); o[low&(l<200)&(Y<h-6),:3]=np.array(MAI)[np.digitize(l,(62,84))][low&(l<200)&(Y<h-6)]
    a=np.zeros_like(o); z=lambda p:F.pm(w,h,[(cx+x,y) for x,y in p])
    for q in(-1,1):         # sleeves of mail, hands
        m=z([(q*5,14),(q*8.6,15),(q*9.4,24),(q*8.8,31),(q*6,31),(q*5.4,22)]); tone(a,m,.7-(X-cx)/30.,MAI,seed+q,.3,1); m=(np.abs(X-cx-q*7.4)<1.8)&(Y>30)&(Y<35); a[m]=(*SKI[1 if q>0 else 2],255)
    sk=z([(-6.4,25),(6.4,25),(8,39),(5,43),(1.4,39),(0,43),(-3,39),(-5.6,42.6),(-8,38)]); tone(a,sk,.62-(X-cx)/22.+np.sin(X*1.5)*.12,PLM,seed+4,.12,1)
    br=z([(-6.6,12),(6.6,12),(7.4,19),(5.8,26),(-5.8,26),(-7.4,19)]); tone(a,br,.66-(X-cx)/17.-(Y-18)/50.,STL,seed+2,.06,1); e=br&(np.abs(X-cx-.5)<.8); a[e]=(*STL[1],255); rect(a,int(cx-6),25,int(cx+7),27,WOOD[1]); rect(a,int(cx-1),25,int(cx+2),27,GLD[2])
    for q in(-1,1):
        m=((X+.5-cx-.5-q*7.6)/3.9)**2+((Y-14.4)/3.6)**2<1; tone(a,m,.86-(X-cx-q*7.6)/11.-(Y-14)/9.,STL,seed+7,.05,1); e=m&~np.roll(m,-1,0); a[e]=(*STL[0],255)
    rect(a,int(cx-3),10,int(cx+5),12,STL[2]); rect(a,int(cx-3),10,int(cx+2),11,STL[4])
    if cloth: m=z([(-7,11),(-2,12),(5,19),(7,26),(3,24),(-2,17),(-7,14)])&br; tone(a,m,.5-(X-cx)/40.,PLM,seed,.2,1)
    m=a[...,3]>0; o[m]=a[m]; body=(Y>=12)&(Y<40)&~m; o[body]=0
    if beard: m=(((X+.5-cx-1)/3.4)**2+((Y-9.6)/3.2)**2<1)&(Y>7); o[m]=(*beard[1],255); o[m&(X<cx)]=(*beard[2],255); o[m&(Y>11)]=(*beard[0],255)
    r=rnd(seed)
    for _ in range(8): x,y=r.randint(int(cx-6),int(cx+7)),r.randint(13,38); o[y,x,3] and dot(o,x,y,STL[0] if y<25 else PLM[0])      # dents
    return o
def lying(p,seed=1,blanket=None,flip=False,breath=0):
    """on the back, seen from above: the figure turned, one shoulder higher, the ground takes the rest"""
    q=np.rot90(p,1).copy(); h,w=q.shape[:2]; o=cv(w+8,h+10); y0=6
    for x in range(w): d=1 if x<13 else 0; d-=breath if 14<x<27 else 0; col=q[:,x]; m=col[:,3]>0; ys=np.where(m)[0]; [o.__setitem__((y0+y+d,x+4),col[y]) for y in ys if 0<=y0+y+d<h+10]
    if blanket:
        Y,X=grid(o); m=(X>w*.44+np.sin(Y*.9)*1.5)&(X<w+3-(Y%5==0)*3)&(Y>y0+1-(X%7<3))&(Y<y0+h+1+(X%9<4)); v=.52+np.sin(X*.42+Y*.2)*.24-(Y-y0-h/2)/60.; tone(o,m,v,blanket,seed,.16,1); e=m&~np.roll(m,1,0); o[e]=(*blanket[-1],255); e=m&~np.roll(m,-1,0); o[e]=(*blanket[0],255)
    if flip: o=o[:,::-1].copy()
    return o,(o.shape[1]//2,y0+h-2)
def sitting(p,breath=0,nod=0,flip=False):
    """back against something, legs stretched out to the side"""
    h,w=p.shape[:2]; o=cv(58,46); up=p[:33].copy(); leg=np.rot90(p[36:],1)[:, :].copy(); lh,lw=leg.shape[:2]; a=leg[...,3]>0; ys=np.where(a.any(1))[0]; leg=leg[ys[0]:ys[-1]+1]; lh=leg.shape[0]; k=max(1,lh//2)
    fl=np.roll(leg[:k+1],0,0); paste(o,leg[k-1:],24,44-(lh-k)-4); paste(o,leg[:k+2],21,44-k-1)
    x0=6; y0=45-33-3; body=up.copy(); hd=body[:11].copy(); body[:11]=0; paste(o,body,x0,y0+breath); paste(o,hd,x0+nod,y0+breath+nod)
    sk=F.pm(58,46,[(x0+4,40),(x0+18,38),(x0+27,41),(x0+25,45),(x0+3,45)]); Y,X=grid(o); tone(o,sk&(Y<45),.6-(X-x0-14)/50.+np.sin(X*.9)*.1,PLM,3,.12,1)
    if flip: o=o[:,::-1].copy()
    return o,((x0+16) if not flip else 58-x0-16,43)
def write(new,frames,foot,body):
    """frames: 4 of rest, 4 of talking"""
    h,w=max(f.shape[0] for f in frames),max(f.shape[1] for f in frames); os.makedirs(N+new,exist_ok=True); S=cv(w*4,h*2)
    for i,f in enumerate(frames): paste(S,f,i%4*w,i//4*h)
    Image.fromarray(S).save(N+f'{new}/{new}.png'); json.dump(dict(id=new,frame=[w,h],foot=list(map(int,foot)),body=list(body),hover=0,directions=['side'],anchors={}),open(N+f'{new}/{new}.json','w'),separators=(',',':'))
    t=f'[gd_resource type="SpriteFrames" load_steps=10 format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/npcs/{new}/{new}.png" id="1"]\n'
    for r in(0,1):
        for c in range(4): t+=f'\n[sub_resource type="AtlasTexture" id="f_{r}_{c}"]\natlas = ExtResource("1")\nregion = Rect2({c*w}, {r*h}, {w}, {h})\n'
    an=lambda n,r,s:'{\n"frames": ['+', '.join('{\n"duration": 1.0,\n"texture": SubResource("f_%d_%d")\n}'%(r,c) for c in range(4))+'],\n"loop": true,\n"name": &"'+n+'",\n"speed": '+s+'\n}'
    open(N+f'{new}/{new}_frames.tres','w').write(t+'\n[resource]\nanimations = ['+an('idle_side',0,'2.0')+', '+an('talk_side',1,'5.0')+']\n')
def stand(new,p):
    o=cv(p.shape[1]+2,p.shape[0]+4); up=lambda d,k:(lambda q:(paste(q,p[40:],1,42),paste(q,p[:41],1,2+d),paste(q,p[:11],1,2+d+k),q)[-1])(o.copy())
    f=[up(0,0),up(0,0),up(1,0),up(1,0),up(0,0),up(0,1),up(0,0),up(1,0)]; write(new,f,((p.shape[1]+2)//2,p.shape[0]+1),(p.shape[1]-4,p.shape[0])); return f[0]
def rest(new,fn,**k):
    f=[fn(breath=b,**k) for b in(0,0,1,1)]; g=[fn(breath=b,**k) for b in(0,1,0,1)]; foot=f[0][1]; write(new,[x[0] for x in f+g],foot,(f[0][0].shape[1]-10,f[0][0].shape[0]-10)); return f[0][0]
GREY=ramp('4e4658','837a8c','b8b0b8'); BLO=ramp('7a5446','b4885a','dcbc7c'); BLK=ramp('241c34','3a2f4a','554862'); RDH=ramp('5a2c34','8c4640','b86a50'); BLA=ramp('3c3650','5a5470','7c7694','a29cb4'); BRO=ramp('432e3c','644648','8a6458','b08a70')
def all_():
    A=soldier(seed=1); B=soldier(hr=GREY,beard=GREY,seed=2); C=soldier('npc_young_woman',hr=RDH,seed=3); D=soldier(hr=BLK,seed=4,cloth=False); E=soldier(hr=BLO,beard=BLO,seed=5); R=[]
    for n,p in(('npc_soldier_a',A),('npc_soldier_b',B),('npc_soldier_c',C),('npc_soldier_d',D),('npc_soldier_e',E)): R.append(stand(n,p))
    R.append(rest('npc_fallen_a',lambda breath:sitting(B,breath))); R.append(rest('npc_fallen_b',lambda breath:sitting(D,breath,0,True)))
    R.append(rest('npc_fallen_c',lambda breath:lying(A,1,None,False,breath))); R.append(rest('npc_fallen_d',lambda breath:lying(E,2,BLA,True,breath))); R.append(rest('npc_fallen_e',lambda breath:lying(C,3,BRO,False,breath))); R.append(rest('npc_fallen_f',lambda breath:lying(D,4,None,True,breath)))
    return R
if __name__=='__main__':
    R=all_(); W=cv(420,150); W[:]=(120,105,110,255); x=4; y=4
    for p in R:
        if x+p.shape[1]>416: x=4; y+=70
        paste(W,p,x,y); x+=p.shape[1]+6
    Image.fromarray(W[...,:3]).resize((1680,600),0).save('/home/claude/v/fallen.png')
