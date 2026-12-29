"""Every movement of The Last Shadow for the game, from oldshadow.py. python3 build_oldshadow.py [show names step]. His scythe is a hand (hx, hy from his shoulder), an angle and a length: ha = 0 is upright, + to the front."""
import sys; WHAT=sys.argv[1:]; sys.argv=sys.argv[:1]
import oldshadow2 as S, boss_pack as BP, math
TAU=2*math.pi; sn=lambda t:math.sin(t*TAU); X,G=S.CX,S.GY
REST=dict(cape=0.,ph=0.,rot=0.,lean=0.,sink=0.,rise=0.,kneel=0.,eyes=1.,arm=0.,hx=33.,hy=-30.,ha=3.,up=62.,low=44.,scs=1.,scf=1.,sc=1.,cx=1.)
def picture(P):
    k={n:P[n] for n in('cape','ph','rot','lean','sink','rise','kneel','cx')}; k['eyes']=int(P['eyes']>.5); d=math.radians(P['ha']); dy=P['kneel']*20-P['rise']; h=(X+P['hx']+P['lean'],G+P['hy']-34+dy); v=(math.sin(d),-math.cos(d))
    if P['arm']>.5 or P['sc']>.5: k['hand']=h      # he always holds it
    k['sc']=((h[0]-v[0]*P['low'],h[1]-v[1]*P['low']),(h[0]+v[0]*P['up'],h[1]+v[1]*P['up'])) if P['sc']>.5 else None; k['scs']=P['scs']; k['scf']=1 if P['scf']>0 else -1
    return S.picture(**k)
D=lambda b=None,**k:{**(b or {}),**k}
HOLD=D(arm=1.,hx=36.,hy=-14.,ha=8.); BACK=D(arm=1.,hx=22.,hy=-40.,ha=-74.,scs=1.3,rot=-6.,lean=-5.,cape=3.); BACK2=D(BACK,ha=-92.,lean=-8.,rot=-9.); SW=D(arm=1.,hx=40.,hy=-20.,ha=82.,scs=1.4,lean=8.,rot=3.,cape=5.); SW2=D(SW,ha=116.,hy=-18.,hx=35.,lean=6.,rot=2.)
LIFT=D(arm=1.,hx=32.,hy=-52.,ha=0.,scs=1.1,rise=6.,cape=4.,rot=2.); PLANT=D(arm=1.,hx=36.,hy=-4.,ha=4.,rise=0.,cape=1.,rot=-3.)
CALL=D(arm=1.,hx=44.,hy=-30.,ha=14.,rise=10.,cape=6.,rot=4.); KN=D(arm=1.,kneel=1.,lean=5.,hx=30.,hy=-16.,ha=16.,rot=-10.,cape=-2.)
MOVES=dict(
 reap=([(0,{}),(.10,HOLD),(.46,BACK),(.84,BACK2),(.98,SW),(1.12,SW2),(1.35,D(SW2,ha=121.)),(1.75,HOLD),(1.9,{})],dict(lock=.56,hit=.97)),
 reap2=([(0,SW2),(.34,BACK),(.58,BACK2),(.72,SW),(.86,SW2),(1.1,D(SW2,ha=121.)),(1.5,HOLD),(1.65,{})],dict(lock=.36,hit=.71)),
 plant=([(0,{}),(.12,HOLD),(.55,LIFT),(.80,D(LIFT,hy=-56.)),(.92,PLANT),(1.3,PLANT),(1.6,{})],dict(hit=.91)),
 call_in=([(0,{}),(.12,HOLD),(.5,CALL)],{}),call_out=([(0,CALL),(.4,{})],{}),
 fall=([(0,D(BACK2,rise=0.)),(.12,D(SW)),(.24,SW2),(.55,D(SW2,ha=121.)),(.95,{})],dict(hit=.12)),
 greet=([(0,D(sink=130.,sc=0.,eyes=0.)),(.8,D(sink=70.,sc=0.,eyes=0.)),(1.7,D(sink=0.,sc=0.,eyes=0.,rise=2.)),(2.3,D(sc=0.,eyes=1.)),(2.9,D(arm=1.,sc=0.,hx=36.,hy=-40.)),(3.1,D(arm=1.,sc=1.,hx=36.,hy=-40.,rise=5.,cape=5.)),(3.5,D(BACK)),(3.66,SW),(3.8,SW2),(4.4,{})],dict(eyes=1.9,scythe=3.05,roar=3.62)),
 pant_in=([(0,{}),(.2,D(HOLD,lean=-4.)),(.55,KN)],dict(knee=.4)),pant_out=([(0,KN),(.6,{})],{}),
 hurt=([(0,D(lean=-6.,rot=-4.)),(.3,{})],{}),
 down=([(0,D(HOLD,lean=-5.)),(.5,KN),(1.0,D(KN,sc=0.,eyes=0.)),(3.,D(KN,sc=0.,eyes=0.,lean=4.))],{}))
B=lambda t,a=1.:dict(ph=t*TAU,cape=1.5*a*sn(t),rot=1.5*a*sn(t-.2),rise=1.5+1.5*sn(t))
LOOPS=dict(idle=(2.6,30,lambda t:B(t)),walk=(1.6,28,lambda t:D(B(t,1.6),arm=1.,hx=36.,hy=-18.,ha=14+3*sn(t),lean=4+1.*sn(t),rot=1.5+2*sn(t-.2),cape=4+2.5*sn(t),rise=4+2*sn(t))),
 call=(1.2,20,lambda t:D(CALL,ph=t*TAU,cape=7+2*sn(t),rot=3+2*sn(t-.2),rise=10+2*sn(t))),
 pant=(1.5,22,lambda t:D(KN,ph=t*TAU,lean=5+1.2*sn(t),rot=-10+1.5*sn(t),rise=1.*sn(t))),
 mourn=(3.2,26,lambda t:D(B(t),sc=0.,eyes=0.)))
if __name__=='__main__': BP.build('last_shadow',picture,MOVES,LOOPS,REST,(S.W,S.H),(X,G),(60,200),show=(WHAT[1].split(','),int(WHAT[2]),'/tmp/h/s2.png') if WHAT[:1]==['show'] else None)
