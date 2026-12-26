"""The Sleeping Knight, boss of the secret place: a hooded cloak of pale stone and cold light, with the scythe he kept for a thousand years.
Drawn by code in big pixels (1 = 2 game pixels), three views. Writes Game/assets/characters/enemies/lily_knight, same files as the ogres."""
from camp_kit import *
import json
ST=ramp('322c50','544e78','7e769e','a8a2c0','d2ccde','f2eef4'); VIO=[H('6a5ce0'),H('a498ff'),H('ece8ff')]; IRO=ramp('3a3a5a','666a90','9aa2c4','dce4f4'); WD=ramp('3c2a40','6a4a54','946a62')
W_,H_,FX,FY=128,118,64,92
def mk(p,smooth=True): return F.pm(W_,H_,[(FX+x,FY-y) for x,y in p],smooth)
def ln(p,w0,w1=None): return F.lm(W_,H_,[(FX+x,FY-y) for x,y in p],w0,w1)
Y,X=np.mgrid[0:H_,0:W_]
def put(o,m,c): o[m]=(*np.array(c,int),255)
def scythe(o,hx,hy,ang,side=1,glow=0.):
    """hand point, angle of the shaft (0 = upright, clockwise), side = where the blade points"""
    a=math.radians(ang); u=np.array((math.sin(a),math.cos(a))); v=np.array((math.cos(a),-math.sin(a)))*side; h=np.array((hx,hy),float); top=h+u*34; end=h-u*22
    m=ln([tuple(end),tuple(h),tuple(top)],2.6,2.6); put(o,m,WD[1]); e=m&~np.roll(m,1,1); put(o,e,WD[2])
    P=[(0,2),(7,6),(16,5),(25,-2),(31,-13),(23,-6),(14,-2),(6,-2),(0,-4)]; bl=mk([tuple(top+v*q[0]+u*q[1]) for q in P]); put(o,bl,IRO[2]); ed=bl&~np.roll(bl,-1,0); put(o,ed,IRO[3]); up=bl&~np.roll(bl,1,0); put(o,up,IRO[1])
    if glow>0:
        g=ndi.binary_dilation(bl,np.ones((3,3)))&~bl; put(o,g,VIO[1] if glow<1 else VIO[2])
    put(o,ln([tuple(top-u*3),tuple(top+u*3)],4,4),IRO[1])
def knight(view='down',t=0.,bob=0,lean=0.,flare=1.,sink=0.,hand=(17,30),ang=8,side=1,behind=False,glow=0.,eyes=1,sway=0.,bare=False):
    """one picture. t = phase of the cloth, lean = pixels to the right at the head, sink 0..1 = down on his knees"""
    o=cv(W_,H_); hgt=1-.36*sink; B=lambda x,y:(x+lean*min(1,y/58.),y*hgt+(bob if y>8 else 0)); q=1 if view!='right' else .82; w=lambda i:math.sin(t*2*math.pi+i*1.7)*1.6
    if behind and not bare: scythe(o,*B(*hand),ang,side,glow)
    hem=[(-23*flare*q+w(0)+sway,1),(-13*q+w(1)+sway*.8,-1+abs(w(2))*.4),(-3+w(3)*.5+sway*.6,-2),(8*q+w(4)+sway*.7,-1+abs(w(5))*.4),(22*flare*q+w(6)+sway,1)]
    cl=mk([B(-9*q,48),B(-15*q,40),B(-16*q,26),(-19*flare*q+w(7)*.6+sway*.5,12*hgt)]+hem+[(18*flare*q+w(8)*.6+sway*.5,12*hgt),B(16*q,26),B(15*q,40),B(9*q,48)])
    if behind is False and view=='up' and not bare: scythe(o,*B(*hand),ang,side,glow)
    v=.62-(X-FX-lean*.5)/46.+(FY-Y)/150.; v=v if view!='right' else v+.06; tone(o,cl,v,ST[:5],3,.10)
    for i,(a,b,c) in enumerate(((-12,-17,1),(-7,-8,0),(-1,0,1),(6,8,0),(11,16,0))):      # folds
        m=ln([B(a*q,38),((a*.6+b*.6)*q+w(i)*.5+sway*.4,18*hgt),(b*flare*q+w(i+2)+sway*.9,2)],1.2,2.6)&cl; put(o,m,ST[c]); m2=np.roll(m,-2,1)&cl&~m; put(o,m2&(X<FX+lean+6),ST[4] if i<2 else ST[3])
    e=cl&~np.roll(cl,-1,0)&(Y>FY-8); put(o,e,ST[0]); torn=cl&(Y>FY-5)&(((X*7+int(t*8))%11)<2); o[torn]=0
    if view!='up':                                           # the split of the cloak, dark inside, plate below
        x0=0 if view=='down' else 5; m=mk([B(x0-4,40),B(x0-5,24),(x0-6+sway*.5,2),(x0+6+sway*.5,2),B(x0+5,24),B(x0+4,40)])&cl; tone(o,m,.18+(FY-Y)/170.,ST[:3],5,.08); put(o,ln([B(x0-4,38),(x0-6+sway*.5,3)],1,1.4)&cl,ST[4])
        for y in(33,27): put(o,ln([B(x0-3,y),B(x0+4,y)],1,1)&cl,ST[3])
    for s_ in((-1,1) if view!='right' else (1,)):           # shoulders: two flat plates
        for k,(yy,ww) in enumerate(((39,12),(45,10))):
            c=B(s_*(11 if view!='right' else 1)*q,yy); m=F.em(W_,H_,FX+c[0],FY-c[1],ww*.62,5.2); tone(o,m,.78-(X-FX-c[0])/22.-(Y-(FY-c[1]))/16.+(.1 if s_<0 else -.1),ST[1:],7+k,.06); e=m&~np.roll(m,-1,0); put(o,e,ST[0]); e=m&~np.roll(m,1,0); put(o,e,ST[5] if s_<0 else ST[4])
    # hood
    hx=0 if view!='right' else 2; hd=mk([B(hx-2,66),B(hx-8,61),B(hx-11,52),B(hx-8,43),B(hx,40),B(hx+8,43),B(hx+11,52),B(hx+7,61)]); tone(o,hd,.80-(X-FX-lean-hx)/26.-(Y-(FY-60*hgt))/60.,ST[1:],9,.08); e=hd&~np.roll(hd,1,0)&(X<FX+lean+hx+4); put(o,e,ST[5]); e=hd&~np.roll(hd,-1,1); put(o,e,ST[1])
    if view=='up': [put(o,ln([B(x,63-abs(x)),B(x*1.5,45)],1,1.4)&hd,ST[2]) for x in(-4,1,5)]
    else:
        fx=hx if view=='down' else hx+5; fc=mk([B(fx,60),B(fx-5.5 if view=='down' else fx-4,55),B(fx-6 if view=='down' else fx-4,48),B(fx-2,43),B(fx+3,43),B(fx+(6 if view=='down' else 5),48),B(fx+(5.5 if view=='down' else 5),55)])&hd; put(o,fc,H('140f26')); r=ndi.binary_dilation(fc,np.ones((3,3)))&~fc&hd; put(o,r,ST[5]); put(o,r&(X>FX+lean+fx+2),ST[3])
        if eyes:
            for ex in((-3,2) if view=='down' else (1,)): c=B(fx+ex,51); a,b=int(round(FX+c[0])),int(round(FY-c[1])); rect(o,a,b,a+2,b+1,VIO[1 if eyes==1 else 2]); eyes>1 and (rect(o,a-1,b,a+3,b+1,VIO[1]),rect(o,a,b,a+2,b+1,VIO[2]))
    if not behind and view!='up' and not bare: scythe(o,*B(*hand),ang,side,glow)
    # arm and glove in front
    c=B(*hand); sh=B((13 if hand[0]>=0 else -13)*q,42)
    if view!='up' or not behind:
        m=ln([sh,((sh[0]+c[0])/2+(2 if hand[0]>=0 else -2),(sh[1]+c[1])/2-2),c],6,4.6); tone(o,m,.6-(X-FX-lean)/50.,ST[:5],4,.06); e=m&~np.roll(m,1,0); put(o,e,ST[4])
        g=F.em(W_,H_,FX+c[0],FY-c[1],3.4,3.2); put(o,g,ST[4]); put(o,g&(Y>FY-c[1]+1),ST[2])
    return outline(o)[1:-1,1:-1].copy()
def petals(o,k,seed=3):
    """k 0..1: the figure falls apart into white petals"""
    a=o[...,3]>0; r=rnd(seed); n=np.repeat(np.repeat(r.rand(H_//2+1,W_//2+1),2,0),2,1)[:H_,:W_]; lim=n+(Y-20)/160.*.5; gone=a&(lim<k*1.5); ys,xs=np.where(gone); o=o.copy(); o[gone]=0
    if len(ys):
        for i in r.choice(len(ys),min(len(ys),26)): x,y=xs[i]+int(r.uniform(-14,14)*k),ys[i]-int(r.uniform(6,30)*k); c=[ST[5],VIO[1],VIO[2]][r.randint(3)]; [dot(o,x+a_,y+b_,c) for a_,b_ in((0,0),(1,0),(1,1)) if 0<=x+a_<W_ and 0<=y+b_<H_]
    return o
def lerpk(keys,n):
    """keys {frame: dict} -> n dicts, numbers in between are interpolated"""
    ks=sorted(keys); names=sorted({a for v in keys.values() for a in v}); o=[]
    full={}; last={}
    for k in ks: last={**last,**keys[k]}; full[k]=dict(last)
    for i in range(n):
        a=max([k for k in ks if k<=i] or [ks[0]]); b=min([k for k in ks if k>=i] or [ks[-1]]); t=0 if a==b else (i-a)/(b-a); d={}
        for m in names:
            if m not in full[a]: continue
            p,q=full[a][m],full[b].get(m,full[a][m]); d[m]=tuple(p[j]+(q[j]-p[j])*t for j in range(2)) if isinstance(p,tuple) else p if isinstance(p,(bool,str)) or m in('side','eyes') else p+(q-p)*t
        o.append(d)
    return o
def anims():
    R={}
    REST=dict(down=dict(hand=(18,30),ang=8,side=-1),right=dict(hand=(9,30),ang=14,side=1),up=dict(hand=(18,30),ang=-6,side=-1,behind=True))
    for v,base in REST.items():
        K=lambda **k:dict(base,**k); P=lambda L,**e:[knight(v,**{'t':i/len(L),**d,**e}) for i,d in enumerate(L)]
        R['idle',v]=[knight(v,t=i/6,bob=round(math.sin(i/6*2*math.pi)),**base) for i in range(6)]
        sw=dict(down=(0,0),right=(-5,-5),up=(0,0))[v]; R['walk',v]=[knight(v,t=i/8*2,bob=round(math.sin(i/8*4*math.pi)*1.3),lean=5 if v=='right' else 0,sway=sw[0]+math.sin(i/8*2*math.pi)*1.5,flare=1.05,**base) for i in range(8)]
        if v=='right': cut={0:K(),3:K(hand=(-6,40),ang=-72,lean=-5,sway=3),5:K(hand=(-8,42),ang=-84,lean=-7,sway=4,glow=.5),7:K(hand=(18,32),ang=70,lean=9,sway=-7,glow=1),8:K(hand=(18,24),ang=112,lean=10,sway=-8,glow=1),10:K(hand=(16,22),ang=118,lean=8,sway=-5),12:K(),13:K()}
        elif v=='down': cut={0:K(),3:K(hand=(20,40),ang=60,lean=4,side=-1),5:K(hand=(21,42),ang=74,lean=5,glow=.5),7:K(hand=(4,24),ang=196,lean=-3,glow=1),8:K(hand=(-10,24),ang=250,lean=-6,glow=1),10:K(hand=(-10,26),ang=256,lean=-5),12:K(hand=(18,30),ang=368),13:K(hand=(18,30),ang=368)}
        else: cut={0:K(),3:K(hand=(20,40),ang=50,lean=4),5:K(hand=(21,42),ang=66,lean=5,glow=.5),7:K(hand=(6,40),ang=-14,lean=-3,glow=1),8:K(hand=(-10,36),ang=-70,lean=-6,glow=1),10:K(hand=(-10,34),ang=-76,lean=-5),12:K(),13:K()}
        R['cut',v]=P(lerpk(cut,14))
        up={0:K(),4:K(hand=(14 if v!='right' else 8,48),ang=0,bob=3,eyes=1),6:K(hand=(14 if v!='right' else 8,50),ang=0,bob=4,eyes=2,glow=.5),8:K(hand=(14 if v!='right' else 10,28),ang=0,bob=-2,eyes=2,glow=1),12:K(hand=(14 if v!='right' else 10,28),ang=0,bob=-1,eyes=2,glow=1),15:K(eyes=1)}
        R['bloom',v]=P(lerpk(up,16))
        g=knight(v,t=.2,**base); R['fade',v]=[petals(g,k/7.) for k in range(1,9)]
        R['hurt',v]=P(lerpk({0:K(lean=-5,bob=-1),2:K(lean=-2)},3))
        dn=lerpk({0:K(eyes=1),3:K(sink=.25,lean=4,ang=-4),6:K(sink=.7,lean=5,ang=0,hand=(16 if v!='right' else 14,34)),9:K(sink=1.,lean=6 if v!='right' else 8,ang=0,hand=(15 if v!='right' else 15,36),flare=1.12)},10); R['down',v]=P(dn)+[knight(v,t=i/6,**{**dn[-1],'bob':-(i in(2,3))}) for i in range(6)]
        R['bare',v]=[knight(v,t=i/6,**{**dn[-1],'bob':-(i in(2,3)),'hand':(8,20),'bare':True}) for i in range(6)]      # after he gave the scythe away
    return R
def pack(b,frames,fps,loops,fall):
    ims=[i for v in frames.values() for i in v]; a=np.any([i[...,3]>0 for i in ims],0); xs=np.where(a.any(0))[0]; ys=np.where(a.any(1))[0]; hw=int(max(FX-xs[0],xs[-1]+1-FX))+1; y0,y1=ys[0],ys[-1]+1; w,h=hw*2,y1-y0; cols=min(4096//w,16); rows=-(-len(ims)//cols); sh=np.zeros((rows*h,cols*w,4),np.uint8); subs=[]; an=[]; i=0
    st=frames['idle','down'][0][...,3]>0; body=np.where(st.any(1))[0]; meta=dict(id=b,pixel=2,frame=[w,h],foot=[hw,int(FY-y0)],body=[64,int(FY-body[0]-18)*2],hover=0,fall=fall,directions=['down','right','up'],anchors={})
    for(n,d),fr in frames.items():
        L=[]
        for im in fr:
            q=np.zeros((h,w,4),np.uint8); s0=max(0,FX-hw); e0=min(W_,FX+hw); q[:,s0-(FX-hw):e0-(FX-hw)]=im[y0:y1,s0:e0]; cx,cy=i%cols*w,i//cols*h; sh[cy:cy+h,cx:cx+w]=q; subs.append(f'[sub_resource type="AtlasTexture" id="f{i}"]\natlas = ExtResource("1")\nregion = Rect2({cx}, {cy}, {w}, {h})\n'); L.append('{\n"duration": 1.0,\n"texture": SubResource("f%d")\n}'%i); i+=1
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_%s",\n"speed": %.1f\n}'%(', '.join(L),'true' if n in loops else 'false',n,d,fps.get(n,12)))
    out=f'{GAME_}/assets/characters/enemies/{b}'; os.makedirs(out,exist_ok=True); Image.fromarray(sh).save(f'{out}/{b}.png'); json.dump(meta,open(f'{out}/{b}.json','w'),separators=(',',':'),default=int)
    open(f'{out}/{b}_frames.tres','w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="res://assets/characters/enemies/%s/%s.png" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n'%(len(subs)+2,b,b,'\n'.join(subs),', '.join(an))); print(b,sh.shape,len(ims),meta['frame'],meta['foot'],meta['body'])
import os; GAME_=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game'))
if __name__=='__main__':
    R=anims(); pack('lily_knight',R,dict(idle=6,walk=10,down=11,bare=4),('idle','walk','bare'),10); rows=[R[k][:16] for k in R if k[0] in('idle','cut','bloom','fade','down') ]; w,h=W_,H_; o=cv(w*16,h*len(rows)); o[:]=(150,140,170,255)
    for j,r in enumerate(rows): [paste(o,im,i*w,j*h) for i,im in enumerate(r)]
    Image.fromarray(o).save('/home/claude/v/kn.png')
