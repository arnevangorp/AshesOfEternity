import sys,os,pickle; sys.path.insert(0,'/home/claude/proj/Tools/art_pipeline')
from px import *; import figs; from PIL import ImageDraw
def cutrgb(n,h,S=8,thr=None,close=None):
    """hi-res colours and mask of one figure of the concept art, h pixels tall in the end"""
    f=f'/tmp/hold/c_{n}_{h}_{S}.npz'
    if os.path.exists(f): z=np.load(f); return z['a'],z['m']
    k,x0,x1,_,c,t,cl=figs.F[n]; im=load(k); sc=im.shape[1]/1200; m=comps(matte(im,thr or t,close=close or cl),110); lb,cn=ndi.label(m,np.ones((3,3))); com=ndi.center_of_mass(m,lb,range(1,cn+1)); keep=np.zeros(cn+1,bool)
    for i,(cy,cx) in enumerate(com): keep[i+1]=x0*sc<=cx<=x1*sc
    if n=='immortal_king':
        for i,(cy,cx) in enumerate(com): keep[i+1]=cx>800*sc
    m=keep[lb]
    if n=='immortal_king': m[int(.80*m.shape[0]):,int(935*sc):int(988*sc)]=False
    ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; a=im[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; mm=m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; W=max(1,int(round(a.shape[1]*h/a.shape[0])))
    a=cv2.resize(a,(W*S,h*S),interpolation=cv2.INTER_AREA if a.shape[0]>h*S else cv2.INTER_NEAREST); mm=cv2.resize(mm.astype(np.uint8),(W*S,h*S),interpolation=0)>0; np.savez(f,a=a,m=mm); return a,mm
def small(a,m,S=8,k=16,con=1.2,sat=1.12,lift=2,cover=.46,blur=1):
    im=cv2.bilateralFilter(a,9,26,9) if blur else a; p=Pal(im,m,k,); src=p.L.copy(); L=src.copy(); mu=np.average(L[:,0]); L[:,0]=np.clip(mu+(L[:,0]-mu)*con+lift,9,95); L[:,1:]*=sat; i=p.idx(im); p.L=L; p.rgb=(np.clip(cv2.cvtColor(L[None].astype(np.float32),cv2.COLOR_LAB2RGB)[0],0,1)*255).round().astype(np.uint8)
    o=down(i.astype(np.int32),m,S,p,cover); al=o[...,3]>0; lb,c=ndi.label(al,np.ones((3,3))); sz=ndi.sum(al,lb,range(1,c+1)); kp=np.zeros(c+1,bool); kp[1:]=np.array(sz)>2; o[~kp[lb]]=0; return o
def grid(L,path,z=10,W=1900,step=10,bg=(86,127,96)):
    c=Image.new('RGB',(W,3200),bg); d=ImageDraw.Draw(c); x,y,r=24,14,0
    for n,o in L:
        i=Image.fromarray(o); i=i.resize((i.width*z,i.height*z),0)
        if x+i.width>W-4: x=24; y+=r+34; r=0
        c.paste(i,(x,y),i); [d.text((x+k*z,y-12),str(k),fill='white') for k in range(0,o.shape[1],step)]; [d.text((x-20,y+k*z),str(k),fill='white') for k in range(0,o.shape[0],step)]; d.text((x,y+i.height+2),n,fill='white'); x+=i.width+34; r=max(r,i.height)
    c.crop((0,0,W,y+r+20)).save(path)
HT=dict(magma_ball=32,ashbound_warrior=40,magma_golem=60,living_furnace=62,magma_knight=74,lost_wisp=34,hollow_wanderer=36,spectral_guardian=54,soul_caller=50,underworld_sentinel=64,azrael=80,halo_sentinel=38,paladin_recruit=38,radiant_knight=50,lightkeeper=48,paladin_archer=48,eternal_sentinel=66,winged_guardian=60)
if __name__=='__main__':
    L=[(n,small(*cutrgb(n,h))) for n,h in HT.items()]
    grid([l for l in L if l[1].shape[0]<=54],'/tmp/wd/g1.png',9); grid([l for l in L if l[1].shape[0]>54],'/tmp/wd/g2.png',9)
