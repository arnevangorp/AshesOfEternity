"""Pictures of the last arena for the game: the place in both lives, the gate, sky and clouds, water, the sleeper on his throne."""
import design_void as DV; from dray_puppet import *; import json
OUT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','Game','assets','environment','void')); os.makedirs(OUT,exist_ok=True)
def save(n,o): Image.fromarray(o).save(f'{OUT}/{n}.png'); print(n,o.shape[1],o.shape[0])
if __name__=='__main__':
    a=DV.build([],(255,0,255),False); b=DV.build([],(0,255,0),False); G=dict(DV.PARTS); same=(a[...,:3].astype(int)-b[...,:3]); al=np.abs(same).sum(-1)<6; al=ndi.binary_opening(al,np.ones((2,2))); a[~al]=0; a[...,3]=np.where(al,255,0); h,w=al.shape; save('base',a)
    # second life: the floor is sky, the stone is only a memory
    c=a.copy(); Y,X=np.mgrid[0:h,0:w]; N=nebula(h,w,31); l=(a[...,:3]@[.3,.59,.11])/255.; r=np.hypot((X-DV.CX)/DV.RX,(Y-DV.CY)/DV.RY); fl=r<1.0; low=Y>DV.CY-DV.RY*np.sqrt(np.clip(1-((X-DV.CX)/DV.RX)**2,0,1))+2; fl&=low; gold=(a[...,0].astype(int)-a[...,2]>10); warm=gold&(l>.62)
    f=np.clip(N*(.16+l[...,None]*.42)+a[...,:3]*.12,0,255); wall=np.clip(a[...,:3]*[.50,.40,.74]+N*.16,0,255); c[...,:3]=np.where(fl[...,None],f,wall); c[fl&gold,:3]=AUR[3]; c[gold&~fl,:3]=np.clip(a[gold&~fl,:3]*[.78,.62,1.1]+20,0,255); 
    win=(np.abs(X-DV.CX)<64)&(Y<DV.CY-DV.RY-8)&(a[...,2]>150)&~gold; c[win,:3]=np.clip(a[win,:3]*1.15+18,0,255); save('base_sky',c)
    g,gx,gy=G['gate']; bk,fr=g.copy(),g.copy(); bk[:,17:]=0; fr[:,:17]=0; save('gate_back',bk); save('gate_front',fr)
    save('fall',np.concatenate([fall(24,64,k*3+1) for k in range(4)],1)); sk=cv(1240,800); z=DV.W_,DV.H_
    W,Hh=1240,800; o=sky(W,Hh,C('0d0a20','15102e','1e173e','2a2050'),.8,np.clip(.25+np.mgrid[0:Hh,0:W][0]/Hh*.7,0,1)); n=fbm(Hh,W,90,8)*.7+fbm(Hh,W,30,4)*.4; q=n+bayer(Hh,W)*.12>.66; o[q,:3]=lerp(o[q,:3],H('3a2468'),.55); stars(o,560,5,C('7a6cc0','b8a8f0','ffffff'),Hh); YY,XX=np.mgrid[0:Hh,0:W]
    for sd,x,y,rx,ry in((3,230,190,380,140),(9,140,450,260,110),(12,1160,130,190,120),(21,640,60,300,80)): over(o,clouds(W,Hh,sd,CLD[:4],np.clip(.60-np.hypot((XX-x)/rx,(YY-y)/ry)*.42,0,.62),66))
    save('sky',o); o=o.copy(); N=nebula(Hh,W,52); o[...,:3]=np.clip(N*.92,0,255); stars(o,700,9,C('b8a0ff','ffffff','ffffff'),Hh); save('sky_two',o)
    for i,sd in enumerate((17,41)): yy=np.mgrid[0:260,0:900][0]; save(f'clouds{i}',clouds(900,260,sd,CLD[1:] if i else CLD[:5],np.clip((yy-30)/200.,0,.70)*np.clip(np.minimum(np.mgrid[0:260,0:900][1],900-np.mgrid[0:260,0:900][1])/160.,0,1),64))
    # he sleeps: breathing, hand under his chin, the broken scythe over his hip
    fr=[]; p0=dict(D0,sit=1.,h=15.,R=(-4.,-6.),L=(6.,19.),fl=(-8.,5.),fr=(8.,5.),sw=0.,hd=(-1.5,2.)); r=Rig('down'); [r.cloth(r.joints(p0),p0,i==0) for i in range(14)]; r.t=0; s,_=scythe_parts(.36); s=turn(s,-4)
    for i in range(8):
        b=math.sin(i/8*2*math.pi); o,j=r.frame(dict(p0,h=15.+.6*b,hd=(-1.5,2.+.5*b)),[],False); r.t=i; x,y=FX+int(round(j['hd'][0])),FY+int(round(j['hd'][1])); [box(o,x+d,y-2,x+d+2,y-1,SK[0]) for d in(-3,1)]; q=o[92:200,100:200].copy(); over(q,s,50-46,108-14-48-int(round(.6*b))-0); fr.append(q)
    save('asleep',np.concatenate(fr,1)); u=[turn(x,t) for x,t in zip(scythe_parts(.5),(18,-24))]; f=cv(170,84); over(f,u[0],-6,-26); over(f,u[1],92,10); save('scythe_floor',f); [save(f'rock{i}',rock(a_,b_,i+2)) for i,(a_,b_) in enumerate(((26,22),(15,13),(9,8)))]
    json.dump(dict(gate=[gx,gy],falls=[list(G['fall-1']),list(G['fall1'])],center=[DV.CX,DV.CY],radius=[DV.RX,DV.RY]),open(f'{OUT}/void.json','w'),separators=(',',':')); print(gx,gy)
    v=big(np.concatenate([fr[0],fr[4]],1),3); W_=cv(v.shape[1],v.shape[0]); W_[:]=(98,86,150,255); over(W_,v); Image.fromarray(W_[...,:3]).save('/tmp/wd/as.png'); t=cv(1040,680); t[...,3]=255; over(t,c); Image.fromarray(t[...,:3]).save('/tmp/wd/bs.png')
