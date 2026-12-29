"""Three pictures of the fight with the other you: your own moves, your own weapon."""
import numpy as np, json, math; from PIL import Image; import hollow_folk as HF
A=HF.A; J=json.load(open(A+'player_blackcloak/player.json')); FX,FY=J['foot']; JS={d:json.load(open(f'{A}{d}/player.json')) for d in('player_wanderer','player_blackcloak')}; FR={d:HF.frames(d) for d in('player_wanderer','player_blackcloak')}; G=Image.open('/home/claude/v/h2.png').convert('RGB')
def weapon(n): return Image.open(f'{A}../weapons/{n}.png').convert('RGBA')
def put(b,im,x,y,a=1.): im=np.array(im); h,w=im.shape[:2]; x,y=int(round(x)),int(round(y)); X0,Y0=max(0,x),max(0,y); X1,Y1=min(b.shape[1],x+w),min(b.shape[0],y+h); s=im[Y0-y:Y1-y,X0-x:X1-x]; m=s[...,3]>60; z=b[Y0:Y1,X0:X1]; z[m]=(z[m]*(1-a)+s[m][:,:3]*a).astype(np.uint8)
def who(b,d,row,f,x,y,w=None,grip=9,arc=None,col=(190,120,255)):
    yy,xx=np.mgrid[0:b.shape[0],0:b.shape[1]]; m=((xx-x)/17.)**2+((yy-y)/6.)**2<1; b[m]=(b[m]*.6).astype(np.uint8); p=FR[d][row][f]; N=JS[d]['anchors'][row][f]['N']; FX,FY=JS[d]['foot']
    if arc: a0,a1,r=arc; t=(np.degrees(np.arctan2(xx//2*2-x,-(yy//2*2-y+24)))+360)%360; q=np.hypot(xx//2*2-x,(yy//2*2-y+24)*1.15); lo,hi=a0%360,a1%360; k=((t-lo)%360)/max(1,(hi-lo)%360); m=(k<=1)&(q<r)&(q>r-18*np.sin(np.clip(k,0,1)*math.pi*.5)); b[m]=np.array(col); m&=q>r-5; b[m]=(244,226,255)
    put(b,p,x-FX,y-FY)
    if w is not None: W=weapon(w); c=Image.new('RGBA',(180,180)); c.paste(W,(90-W.width//2,90-W.height+grip)); put(b,c.rotate(-N[2],resample=0),x+N[0]-90,y+N[1]-90)
def arena(cx=1664,cy=792,w=420,h=236): return np.array(G.crop((cx-w//2,cy-h//2,cx+w//2,cy+h//2)))
def pictures():
    a=arena(); who(a,'player_blackcloak','heavy_left',3,258,140,'star_asleep',arc=(-120,-20,66)); who(a,'player_wanderer','heavy_right',3,150,146,'star_asleep',arc=(20,120,66))
    b=arena(); who(b,'player_blackcloak','light_left',3,262,132,'water_axe',arc=(-130,-30,58),col=(110,200,240)); who(b,'player_wanderer','run_left',2,140,170,'water_axe')
    c=arena(); o=HF.other(); m=o[...,3]>0; who(c,'player_wanderer','idle_right',0,140,146,'star_asleep'); put(c,FR['player_blackcloak']['down_left'][1],262-FX,140-FY); return a,b,c
if __name__=='__main__': I=pictures(); Image.fromarray(np.concatenate(I,1)).resize((1890,354),0).save('/tmp/k4/duel.png')
