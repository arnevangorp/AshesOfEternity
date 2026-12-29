"""The film in the middle of the fight: he goes down on one knee, the mountain answers, his cape burns and becomes wings. 640 x 360, 16 pictures a second."""
import sys,os,math; H_=os.path.dirname(os.path.abspath(__file__)); sys.argv=sys.argv[:1]; sys.path[:0]=['/tmp/hold',H_]
from magma_gif import *; import magma_gif as MG; from PIL import ImageDraw,ImageFont
FT=os.path.join(H_,'..','..','Game/assets/fonts/'); JS=ImageFont.truetype(FT+'body_jersey15.ttf',24); NM=ImageFont.truetype(FT+'heading_im_fell_english_sc.ttf',22)
BX,BY=560,430; OUT=[]; ST={}
def world(k,t,dark,glow=.3,up=0.,cracks=0.,ringp=0.,burn=0.,swell=1.,geyser=0.,shake=0,player=True):
    """one picture of the arena. up: how far the fire has climbed in him"""
    o=BGR.copy(); L=[(BX,BY-50,130,glow)]; n=9; C_=[]
    if cracks>0:
        for j in range(n):
            a=j/n*6.283+.2; q=line(BX+math.cos(a)*16,BY+math.sin(a)*8,BX+math.cos(a+.12)*R1[0]*.98,BY-10+math.sin(a+.12)*R1[1]*.98,24,j+3); m=max(2,int(25*min(1,cracks*(1.1 if j%2 else .9)))); C_.append(q[:m]); L+=[(x,y,34,.5) for x,y in q[:m:3]]
    if ringp: L+=[(CX+math.cos(a)*R2[0],CY+math.sin(a)*R2[1],34,.62*ringp) for a in np.arange(0,6.28,.16)]
    o=lit(o,L,dark); 
    if swell: z=o[hot].astype(float); o[hot]=np.clip(z*(1+.14*swell*math.sin(t*.7)),0,255).astype(np.uint8)
    for j,q in enumerate(C_): q=[(int(u)//2*2,int(v)//2*2) for u,v in q]; [cv2.polylines(o,[np.array(q,np.int32)],False,FL[c],w) for w,c in((11,0),(7,1),(3,3 if (t//2+j)%3 else 4))]
    late=ring(o,R2,t,ringp) if ringp else []
    if geyser:
        for j in range(12):
            a=j/12*6.283+.2; x=CX+math.cos(a)*R2[0]*.92; y=CY+math.sin(a)*R2[1]*.92; h=geyser*(120+34*math.sin(t*.8+j*2)); [cv2.rectangle(o,(int(x-w)//2*2,int(y-h*hh)//2*2),(int(x+w)//2*2,int(y)),FL[c],-1) for w,hh,c in((9,1,1),(6,.92,2),(3,.8,4))]; [flame(o,x+d,y-h*.93,40,t,d+j) for d in(-8,-2,5)]
    im=B[k]; shade(o,BX,BY-1,64); p=fr('idle_up',t//8%4)
    paste_(o,im,BX-150,BY-208)
    if burn:                                                                # the cape is burning: fire on every red bit of it
        r=np.random.RandomState(5); m=(im[...,3]>0)&(im[...,0]>150)&(im[...,1]<110)&(im[...,2]<90); ys,xs=np.where(m)
        for i in r.permutation(len(xs))[:int(120*burn)]: flame(o,BX-150+xs[i],BY-208+ys[i],14+26*burn*r.rand(),t,i%17)
    if player: shade(o,600,579,13); paste_(o,p,600-32,580-62)
    for x,y,q,i in late: y>BY and flame(o,x,y,q,t,i)
    r=np.random.RandomState(t)
    for i in range(int(20+50*glow)): e=(i*97+9*t*(1+i%3))%HH2; x=(i*211+int(12*math.sin(t*.1+i)))%WW; o[HH2-1-e:HH2+1-e,x:x+2]=FL[2+i%3]
    if shake: o=np.roll(o,(r.randint(-shake,shake+1)//2*2,r.randint(-shake,shake+1)//2*2),(0,1))
    return o
def cam(o,cx,cy,z,flash=0.,bars=34,say=None,fade=0.):
    w,h=int(640/z),int(360/z); x=int(np.clip(cx-w/2,0,WW-w)); y=int(np.clip(cy-h/2,0,HH2-h)); q=cv2.resize(o[y:y+h,x:x+w],(640,360),interpolation=cv2.INTER_NEAREST)
    if flash: q=np.clip(q*(1-flash)+np.array((255,220,160))*flash,0,255).astype(np.uint8)
    if fade: q=(q*(1-fade)).astype(np.uint8)
    q[:bars]=0; q[360-bars:]=0
    if say:
        im=Image.fromarray(q); d=ImageDraw.Draw(im); d.text((320,342),say,font=JS,fill=(24,14,26),anchor='mm',stroke_width=3,stroke_fill=(24,14,26)); d.text((320,342),say,font=JS,fill=(255,236,206),anchor='mm'); q=np.array(im)
    OUT.append(q)
def run():
    t=0; e=lambda u:u*u*(3-2*u)
    for i in range(26): shot_=world(f'k{i//5%4}',t,.30+.35*min(1,i/14),glow=.35); cam(shot_,BX,BY-60,2,bars=int(34*min(1,(i+2)/8)),say='"Enough."' if i>12 else None); t+=1
    ST['a']=OUT[-1]
    for i in range(30): u=i/29; k=f'r{min(5,int(u*6))}' if u>.3 else f'k{i//5%4}'; o=world(k,t,.72,glow=.30+.22*u,cracks=u*1.0,shake=2 if u>.5 else 0); cam(o,BX,BY-60+10*u,2,say='"I was being careful."' if 5<i<28 else None); i==24 and ST.__setitem__('b',OUT[-1]); t+=1
    for i in range(14): u=i/13; o=world(f'r{2+min(3,int(u*4))}',t,.80,glow=.5,cracks=1,shake=2); cam(o,BX+2,BY-84-8*u,3.6); i==10 and ST.__setitem__('c',OUT[-1]); t+=1
    for i in range(22): u=i/21; o=world('r5',t,.80,glow=.55+.25*u,cracks=1,burn=min(1,.1+u*1.1),shake=3); cam(o,BX,BY-60,2); i==17 and ST.__setitem__('d',OUT[-1]); t+=1
    for i in range(12): o=world(f'w{min(2,i//4)}',t,.80,glow=.7,cracks=1,shake=3,burn=0); cam(o,BX,BY-70,2,flash=max(0,.8-i*.2)); t+=1
    for i in range(6): o=world(f'o{min(1,i//3)}',t,.78,glow=.8,cracks=1,shake=6); cam(o,BX,BY-80,1.6,flash=(.1,.3,.6,.9,.8,.6)[i]); t+=1
    for i in range(40): u=min(1,i/10); o=world('o2' if i<3 else f'ro{i//3%4}',t,.72,glow=.62,cracks=1,ringp=min(1,i/5)*min(1,max(0,(38-i)/6)),geyser=max(0,math.sin(min(1,i/22)*3.14)),shake=6 if i<14 else 0); cam(o,BX,BY-50+10*u,1,flash=max(0,.7-i*.12),bars=34 if i<32 else int(34*(1-(i-31)/8))); i==11 and ST.__setitem__('e',OUT[-1]); i==27 and ST.__setitem__('f',OUT[-1]); t+=1
if __name__=='__main__':
    run(); pickle.dump(ST,open('/home/claude/v/phasestills.pkl','wb')); O='/mnt/user-data/outputs/level2/'; q=Image.fromarray(np.concatenate([OUT[i][::2,::2] for i in range(3,len(OUT),8)],0)).quantize(128,method=Image.MEDIANCUT,dither=0); L=[Image.fromarray(f).quantize(palette=q,dither=0) for f in OUT]; f=O+'5b Film - the change.gif'; L[0].save(f,save_all=True,append_images=L[1:],duration=62,loop=0,optimize=False); print(len(OUT),os.path.getsize(f)/1e6)
    w=Image.new('RGB',(1920,720)); [w.paste(Image.fromarray(ST[k]),(i%3*640,i//3*360)) for i,k in enumerate('abcdef')]; w.save('/tmp/v2/ph.png')
