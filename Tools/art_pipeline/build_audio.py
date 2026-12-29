from paths import *
import numpy as np, wave, subprocess, os
OUT=CUT+'/audio'; os.makedirs(OUT,exist_ok=True); SR=22050; rs=np.random.RandomState(3)
def t(d): return np.arange(int(SR*d))/SR
def env(x,a=.004,k=6): n=len(x); T=np.arange(n)/SR; return x*np.minimum(1,T/a)*np.exp(-k*T)*np.minimum(1,(n-np.arange(n))/200)
def nz(d): return rs.uniform(-1,1,int(SR*d))
def lp(x,c):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/c)**4)**.5,len(x))
def bp(x,a,b): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*((1/(1+(a/np.maximum(f,1))**4)**.5)*(1/(1+(f/b)**4)**.5)),len(x))
def sw(f0,f1,d,k=1): T=t(d); f=f0+(f1-f0)*(T/d)**k; return np.sin(2*np.pi*np.cumsum(f)/SR)
def save(n,x,v=.8):
    x=x/max(1e-6,np.abs(x).max())*v; w=wave.open(f'{OUT}/{n}.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
d=.22; save('swing',bp(nz(d),700,3200)*np.sin(np.pi*np.minimum(1,t(d)/d))**2,.42)
save('hit',env(bp(nz(.16),300,2600),.001,26)+env(sw(210,80,.16),.001,18)*.9,.7)
save('hit_heavy',env(bp(nz(.34),90,1200),.001,13)+env(sw(120,42,.34),.001,9)*1.4,.85)
save('fire',env(lp(nz(.5),1500)*(1+.4*np.sin(2*np.pi*23*t(.5))),.03,6)+env(sw(160,90,.5),.02,7)*.5,.6)
save('fire_hit',env(lp(nz(.42),1100),.002,10)+env(sw(150,45,.42),.002,9),.75)
save('hurt',env(bp(nz(.2),200,1500),.001,20)*.6+env(np.sign(sw(260,130,.2))*.35,.002,15),.6)
save('slam',env(lp(nz(.7),420),.002,6)*1.3+env(sw(85,30,.7),.002,5)*1.3,.95)
def bell(f,d,k=5): T=t(d); return sum(a*np.sin(2*np.pi*f*m*T)*np.exp(-k*q*T) for m,a,q in((1,1,1),(2.01,.4,1.7),(3.03,.18,2.6)))*np.minimum(1,T/.004)
def seq(notes,step,d,k=5):
    x=np.zeros(int(SR*(step*len(notes)+d)))
    for i,f in enumerate(notes): b=bell(f,d,k); a=int(i*step*SR); x[a:a+len(b)]+=b
    return x*np.minimum(1,(len(x)-np.arange(len(x)))/400)
save('potion',np.concatenate([sum(env(sw(300+90*i,520+90*i,.09),.004,22) if j==i else env(sw(1,1,.09)) for j in range(4)) for i in range(4)])+0,.4); p=seq([523,659,784],.07,.5,7); save('heal',p,.5); save('mana',seq([440,587,880],.07,.5,7),.5)
save('pickup',seq([784,988],.06,.3,10),.45); save('ui_move',seq([660],.0,.07,45),.25); save('ui_select',seq([440,660],.05,.25,12),.4); save('deny',env(sw(170,140,.16),.004,12)+env(sw(120,100,.16),.004,12)*.6,.45)
save('incapacitated',seq([392,330,262],.13,.9,4)*.8+np.pad(env(sw(110,50,.5),.004,7),(0,int(SR*(.13*3+.9))-int(SR*.5))),.6)
save('shoot',env(sw(900,340,.22),.003,14)*.6+env(bp(nz(.22),1200,5000),.002,22)*.5,.42); save('shrine',seq([523,659,784,1047,1319],.11,1.3,3),.5)
save('charge',env(lp(nz(.5),700)*np.linspace(.2,1,int(SR*.5)),.15,2)+sw(60,140,.5)*.4*np.linspace(0,1,int(SR*.5)),.5)
T_=t(1.3); g_=sum(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*5.3*T_)+.06*np.sin(2*np.pi*31*T_)))/SR))*a for f,a in((62,1),(93,.6),(47,.8)))
save('roar',lp(g_+nz(1.3)*1.1,620)*np.minimum(1,T_/.12)*np.exp(-1.6*np.maximum(0,T_-.5))*np.minimum(1,(1.3-T_)/.1),.85)
save('fanfare',seq([523,659,784,1047],.13,1.4,2.4)*.8+np.pad(seq([262,330,392,523],.13,1.4,2.4)*.5,(0,0)),.5); save('unlock',seq([392,523,659],.1,.7,5),.45); save('step',env(bp(nz(.06),500,2500),.001,70),.18)
# ambient loops: rendered circularly so the end flows into the start
def loop(name,chords,bar,mel,wind,vol):
    N=int(SR*bar*len(chords)); L=np.zeros((N,2)); T=np.arange(N)/SR
    def add(x,at,pan=0):
        i=(int(at*SR)+np.arange(len(x)))%N; np.add.at(L[:,0],i,x*(1-pan*.5)); np.add.at(L[:,1],i,x*(1+pan*.5))
    for c,ch in enumerate(chords):
        for j,n in enumerate(ch):
            f=440*2**((n-69)/12); d=bar*1.7; TT=t(d); e=np.sin(np.pi*TT/d)**1.4
            x=sum(np.sin(2*np.pi*f*(1+dt)*TT+rs.rand()*6)+.35*np.sin(2*np.pi*2*f*(1+dt)*TT) *.6 for dt in(-.0022,0,.0025)); add(x*e*.09*(1.5 if j==0 else 1),c*bar-bar*.35,[0,-.7,.7,.3][j%4])
    for at,n,v in mel: 
        b=bell(440*2**((n-69)/12),3.2,1.5)*v; add(b*.16,at,.3); 
        for e_,g in((.38,.45),(.76,.22),(1.14,.1)): add(b*.16*g,at+e_,-.5 if e_<.5 else .5)
    w=lp(rs.normal(size=N),380); w*=(.6+.4*np.sin(2*np.pi*T/(N/SR)*3)); L+=w[:,None]*wind
    L=L/np.abs(L).max()*vol; ww=wave.open(CUT+f'/{name}.wav','wb'); ww.setparams((2,2,SR,0,'NONE','')); ww.writeframes((L*32767).astype('<i2').tobytes()); ww.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',CUT+f'/{name}.wav','-c:a','libvorbis','-q:a','4',f'{OUT}/{name}.ogg'],check=True)
loop('music_menu',[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62),(45,57,60,64),(38,53,57,62),(41,53,60,65),(40,52,56,64)],5,[(2.5,76,1),(5.6,72,.8),(8.4,69,.8),(12.5,79,.9),(15,74,.7),(18.5,71,.7),(22.5,76,1),(25.4,77,.8),(28,74,.7),(32.5,72,.8),(35.5,71,.8),(38,68,.6)],.5,.55)
loop('music_room',[(38,50,57,62),(38,50,55,60),(34,50,53,58),(36,48,55,60)],7,[(3.5,74,.6),(10.5,72,.5),(17.8,69,.6),(24.5,67,.5)],.9,.45)
def tune(name,bpm,chords,mel,vol):
    b=60/bpm; N=int(SR*b*4*len(chords)); L=np.zeros((N,2))
    def add(x,at,pan=0): i=(int(at*SR)+np.arange(len(x)))%N; np.add.at(L[:,0],i,x*(1-pan*.5)); np.add.at(L[:,1],i,x*(1+pan*.5))
    def nt(n): return 440*2**((n-69)/12)
    def pluck(f,d,v,k=6): T=t(d); return (np.sin(2*np.pi*f*T)+.5*np.sin(4*np.pi*f*T)*np.exp(-6*T)+.2*np.sign(np.sin(2*np.pi*f*T))*np.exp(-10*T))*np.exp(-k*T)*np.minimum(1,T/.004)*np.minimum(1,(d-T)/.02)*v
    for c,ch in enumerate(chords):
        for q in range(4): add(pluck(nt(ch[0]-12 if q%2==0 else ch[2]-12),b*.9,.30,4),(c*4+q)*b,-.1)
        for q in range(8): add(pluck(nt(ch[q%len(ch)]+12),b*.5,.10,8),(c*4+q*.5)*b,.4 if q%2 else -.4)
        for q in (1,3): add(env(bp(nz(.05),2500,8000),.001,60)*.10,(c*4+q)*b,.2)
    for at,n,d in mel: x=pluck(nt(n),d*b+.35,.32,2.6); add(x,at*b,.1); add(x*.25,at*b+b*.75,-.5)
    L=L/np.abs(L).max()*vol; ww=wave.open(CUT+f'/{name}.wav','wb'); ww.setparams((2,2,SR,0,'NONE','')); ww.writeframes((L*32767).astype('<i2').tobytes()); ww.close(); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',CUT+f'/{name}.wav','-c:a','libvorbis','-q:a','4',f'{OUT}/{name}.ogg'],check=True)
D_=(50,57,62,65); Bb=(46,53,58,62); F_=(53,57,60,65); C_=(48,55,60,64); Gm=(43,50,55,58); A_=(45,52,57,61)
tune('music_map',104,[D_,Bb,F_,C_,D_,Gm,A_,D_],[(0,69,1),(1,74,.5),(1.5,76,.5),(2,77,1.5),(3.5,76,.5),(4,74,1),(5,70,1),(6,74,2),(8,72,1),(9,77,.5),(9.5,79,.5),(10,81,1.5),(11.5,79,.5),(12,76,1),(13,72,1),(14,76,2),(16,74,.5),(16.5,76,.5),(17,77,1),(18,81,1),(19,77,1),(20,79,1),(21,74,1),(22,70,1),(23,74,1),(24,76,1),(25,73,1),(26,69,1),(27,73,1),(28,74,3)],.5)
print(os.listdir(OUT))

loop('music_intro',[(33,45,52,60),(33,45,53,60),(29,41,53,57),(31,43,50,58),(33,45,52,57),(26,38,50,57),(29,41,48,56),(28,40,52,59)],9,[(5,69,.7),(9.6,72,.6),(14,71,.5),(20,65,.7),(24.5,64,.6),(31,62,.7),(38,69,.8),(42.5,76,.5),(47,65,.6),(52,62,.7),(57,68,.6),(61.5,72,.6),(66,71,.7),(69,68,.5)],.7,.6)
loop('music_village',[(45,57,60,64),(43,55,59,62),(41,53,57,60),(43,55,58,62),(38,53,57,62),(45,57,60,64),(41,53,60,65),(40,52,56,64)],6,[(.6,69,.8),(2.1,72,.6),(3.6,76,.8),(7,74,.7),(9.2,71,.6),(13,69,.8),(15.2,65,.6),(19,67,.7),(21.4,70,.5),(25,74,.8),(27,69,.6),(31,72,.8),(33.2,76,.6),(37,77,.7),(39.4,72,.6),(43,71,.8),(45.4,68,.6)],.45,.5)
loop('music_ruins',[(38,50,57,60),(38,50,53,57),(34,46,53,58),(41,48,53,57),(43,50,55,58),(38,50,57,62),(34,46,50,57),(45,49,52,57)],7,[(1.2,74,.7),(4.6,77,.5),(8.4,76,.6),(12.2,69,.6),(16,70,.7),(19.4,74,.5),(24,72,.6),(29.6,70,.7),(33,67,.5),(37.4,69,.7),(40.4,74,.5),(45,77,.6),(47.6,74,.5),(51.5,73,.6)],.75,.45)
# the keep: low and slow, iron underneath
loop('music_keep',[(33,45,48,52),(32,44,48,53),(29,41,48,53),(28,40,47,52),(33,45,50,53),(31,43,46,50),(29,41,45,53),(28,40,44,50)],6,[(2,69,.6),(6.5,68,.6),(13,72,.5),(19,71,.6),(25,74,.5),(28,72,.5),(31.5,70,.6),(38,69,.5),(43.5,68,.6)],.9,.45)
def battle(name,bpm,bars,mel,vol):
    """music for a boss: drums, a driving low string line and a horn on top"""
    b=60/bpm; N=int(SR*b*4*len(bars)); L=np.zeros((N,2)); hz=lambda n:440*2**((n-69)/12)
    def add(x,at,pan=0): i=(int(at*SR)+np.arange(len(x)))%N; np.add.at(L[:,0],i,x*(1-pan*.5)); np.add.at(L[:,1],i,x*(1+pan*.5))
    def drum(v,f=52): T=t(.45); return (np.sin(2*np.pi*(f*T+18*(1-np.exp(-T*22))/22*2))*np.exp(-T*9)+lp(nz(.45),900)*np.exp(-T*30)*.6)*v
    def saw(f,d,v): T=t(d); return sum(np.sin(2*np.pi*f*k*T+k)/k*np.exp(-T*k*.9) for k in range(1,7))*np.exp(-T*3.2)*np.minimum(1,T/.006)*np.minimum(1,(d-T)/.02)*v
    def horn(f,d,v): T=t(d); e=np.minimum(1,T/.09)*np.minimum(1,(d-T)/.18); return sum(np.sin(2*np.pi*f*k*T*(1+.0012*np.sin(2*np.pi*4.6*T)))/k**1.4 for k in range(1,6))*e*v
    for c,ch in enumerate(bars):
        at=c*4*b
        for q,v in((0,1),(1.5,.6),(2,.9),(3,.55),(3.5,.7)): add(drum(v*.55),at+q*b)
        for q in(1,3): add(env(bp(nz(.12),1500,6000),.001,26)*.13,at+q*b,.2)
        for q in range(8): n=ch[0] if q in(0,2,3,6) else ch[1 if q in(1,5) else 2]-12; add(saw(hz(n),b*.46,.20 if q%2==0 else .15),at+q*.5*b,-.25)
        for j,n in enumerate(ch): add(horn(hz(n+12),b*3.9,.045),at,[-.6,0,.6][j%3])
    for at,n,d in mel: add(horn(hz(n),d*b,.15),at*b,.1); add(horn(hz(n-12),d*b,.08),at*b,-.3)
    L=L/np.abs(L).max()*vol; ww=wave.open(CUT+f'/{name}.wav','wb'); ww.setparams((2,2,SR,0,'NONE','')); ww.writeframes((L*32767).astype('<i2').tobytes()); ww.close(); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',CUT+f'/{name}.wav','-c:a','libvorbis','-q:a','4',f'{OUT}/{name}.ogg'],check=True)
battle('music_boss',132,[(33,40,45),(33,40,45),(29,36,41),(28,35,40),(33,40,45),(31,38,43),(29,36,41),(28,35,40),(26,33,38),(33,40,45),(29,36,41),(28,35,40),(33,40,45),(31,38,43),(29,36,41),(28,32,40)],[(8,57,1.5),(9.5,60,.5),(10,64,2),(12,62,1),(13,60,1),(14,59,2),(16,57,3),(20,62,1),(21,60,1),(22,59,2),(24,60,2),(26,57,2),(28,56,4),(32,65,2),(34,62,2),(36,64,3),(40,60,1.5),(41.5,62,.5),(42,64,2),(44,59,4),(48,69,3),(52,67,2),(54,62,2),(56,65,2),(58,60,2),(60,64,1),(61,62,1),(62,59,1),(63,56,1)],.6)
# level 2: sneaking. A slow heartbeat, a few plucked notes, a lot of room between them
def sneak(name,bpm,chords,mel,vol):
    b=60/bpm; N=int(SR*b*8*len(chords)); L=np.zeros((N,2)); T_=np.arange(N)/SR; hz=lambda n:440*2**((n-69)/12)
    def add(x,at,pan=0): i=(int(at*SR)+np.arange(len(x)))%N; np.add.at(L[:,0],i,x*(1-pan*.5)); np.add.at(L[:,1],i,x*(1+pan*.5))
    def pluck(f,d,v,k=5): T=t(d); return (np.sin(2*np.pi*f*T)+.45*np.sin(4*np.pi*f*T)*np.exp(-7*T)+.2*np.sin(6*np.pi*f*T)*np.exp(-12*T))*np.exp(-k*T)*np.minimum(1,T/.004)*np.minimum(1,(d-T)/.02)*v
    def heart(v): T=t(.5); return (np.sin(2*np.pi*(46*T+14*(1-np.exp(-T*20))/20*2))*np.exp(-T*9)+lp(nz(.5),260)*np.exp(-T*18)*.5)*v
    for c,ch in enumerate(chords):
        at=c*8*b; d=b*8*1.5; TT=t(d); e=np.sin(np.pi*TT/d)**1.3
        for j,n in enumerate(ch[:3]): add(sum(np.sin(2*np.pi*hz(n)*(1+q)*TT+j) for q in(-.002,.002))*e*.05*(1.5 if j==0 else 1),at-b*1.6,[0,-.6,.6][j])
        for q,v in((0,.5),(.75,.3),(4,.45),(4.75,.26)): add(heart(v),at+q*b)
        for q,k in((1.5,0),(2,2),(3.5,1),(5.5,3),(6,2),(7,1)): add(pluck(hz(ch[k%len(ch)]+12),b*1.4,.13,5),at+q*b,-.45 if k%2 else .45)
        for q in(2.5,6.5): add(env(bp(nz(.06),3000,8000),.001,50)*.05,at+q*b,.3)
    for at,n,v in mel: x=pluck(hz(n),b*3,.22*v,1.9); add(x,at*b,.15); add(x*.3,at*b+b*.75,-.6); add(x*.12,at*b+b*1.5,.6)
    w=lp(rs.normal(size=N),420); L+=(w*(.5+.5*np.sin(2*np.pi*T_/(N/SR)*4)))[:,None]*.35
    L=L/np.abs(L).max()*vol; ww=wave.open(CUT+f'/{name}.wav','wb'); ww.setparams((2,2,SR,0,'NONE','')); ww.writeframes((L*32767).astype('<i2').tobytes()); ww.close(); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',CUT+f'/{name}.wav','-c:a','libvorbis','-q:a','4',f'{OUT}/{name}.ogg'],check=True)
sneak('music_camp',92,[(38,45,53,57),(38,46,53,58),(36,43,51,55),(38,45,50,57),(34,46,50,53),(36,43,52,55),(33,45,49,52),(38,45,53,57)],[(3,74,1),(6,77,.7),(12.5,73,.8),(20,72,.8),(23,75,.6),(29,69,.9),(35,70,.8),(38,74,.6),(44.5,76,.7),(51,73,.9),(54,69,.6),(60,74,.8)],.5)
def blow(f,d,v): T=t(d); e=np.minimum(1,T/.02)*np.minimum(1,(d-T)/.09); return sum(np.sin(2*np.pi*f*k*T)/k**1.1 for k in range(1,7))*e*v
save('alert',np.concatenate([blow(196,.13,.8),blow(294,.34,1)]),.5)
# level 4: the King burns. Faster and lower than the other fights, with a melody that keeps falling back to where it began
battle('music_king',146,[(26,38,41),(26,38,41),(34,41,46),(33,40,45),(26,38,41),(31,38,43),(34,41,46),(33,40,45),(31,38,43),(26,38,41),(27,34,39),(33,40,45),(26,38,41),(34,41,46),(31,38,43),(33,37,40)],[(0,62,3),(3,65,1),(4,69,3),(7,67,1),(8,65,2),(10,62,2),(12,61,3),(16,62,3),(19,65,1),(20,70,3),(23,69,1),(24,65,2),(26,67,2),(28,64,4),(32,70,2),(34,69,2),(36,65,3),(39,62,1),(40,63,2),(42,67,2),(44,64,4),(48,74,3),(51,72,1),(52,70,2),(54,69,2),(56,67,2),(58,65,2),(60,61,4)],.62)
# a blow you hold back: strength gathers, and a short clear sign that it is full
T=t(1.1); save('gather',(np.sin(2*np.pi*(70*T+34*T*T))*.7+np.sin(2*np.pi*(140*T+72*T*T))*.28+np.sin(2*np.pi*(211*T+104*T*T))*.12*(1+np.sin(2*np.pi*11*T)))*np.minimum(1,T/.35)*np.minimum(1,(1.1-T)/.25),.3)
save('ready',bell(1318,.6,7)*.8+np.pad(bell(1976,.5,8)*.6,(int(SR*.6)-int(SR*.5),0)),.4)
