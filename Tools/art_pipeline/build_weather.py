"""Sounds of the weather (rain loops, thunder), digging, and the music of the sword field. Writes straight into Game/assets/audio.
Uses the small tools at the top of build_audio.py."""
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'build_audio.py')).read().split("loop('music_menu'")[0]; exec(src.split("d=.22; save('swing'")[0]); exec('def bell'+src.split('def bell')[1].split('def seq')[0]); exec('def loop'+src.split('def loop')[1])
rs=np.random.RandomState(77); A=GAME+'/assets/audio'
def ogg(name,L,vol):
    L=L/np.abs(L).max()*vol; ww=wave.open(CUT+f'/{name}.wav','wb'); ww.setparams((2,2,SR,0,'NONE','')); ww.writeframes((L*32767).astype('<i2').tobytes()); ww.close(); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',CUT+f'/{name}.wav','-c:a','libvorbis','-q:a','4',f'{A}/{name}.ogg'],check=True)
def rain(name,sec,hiss,body,drops,vol):
    """noise made in one circle, so the end runs into the start; on top of it single drops, near and far"""
    N=SR*sec; f=np.fft.rfftfreq(N,1/SR); L=np.zeros((N,2)); T=np.arange(N)/SR
    for c in(0,1):
        def band(a,b,g): p=rs.uniform(0,2*np.pi,len(f)); m=(1/(1+(a/np.maximum(f,1))**4)**.5)*(1/(1+(f/b)**4)**.5)/np.maximum(f,40)**.32; x=np.fft.irfft(m*np.exp(1j*p),N); return x/x.std()*g
        sw_=1+.16*np.sin(2*np.pi*T/sec*2+c)+.10*np.sin(2*np.pi*T/sec*5+c*2); L[:,c]=(band(1400,8200,hiss)+band(160,700,body))*sw_
    for _ in range(drops):
        d=rs.uniform(.012,.05); fr=rs.uniform(900,3800); x=np.sin(2*np.pi*fr*t(d)*(1+t(d)*rs.uniform(0,6)))*np.exp(-t(d)*rs.uniform(90,190)); i=(rs.randint(N)+np.arange(len(x)))%N; v=rs.uniform(.15,1)**2.2*1.6; p=rs.uniform(-1,1); np.add.at(L[:,0],i,x*v*(1-p*.7)); np.add.at(L[:,1],i,x*v*(1+p*.7))
    ogg(name,L,vol)
rain('rain',14,.42,.10,900,.50); rain('storm',14,.50,.26,1500,.62)
def thunder(name,near,sec,seed):
    """a crack when it is close, then a long roll that comes back a few times"""
    global rs; rs=np.random.RandomState(seed); N=int(SR*sec); T=np.arange(N)/SR; x=np.zeros(N)
    if near: c=nz(.5); c=bp(c,300,5200)*np.exp(-t(.5)*11)*(1+1.4*(rs.rand(len(c))>.985)); x[:len(c)]+=c*2.3
    e=np.minimum(1,T/(.03 if near else .5))*np.exp(-T*(1.05 if near else .8)); 
    for at,w,v in((.5,.35,.7),(1.1,.5,.6),(1.9,.6,.45),(2.7,.7,.25)): e+=v*rs.uniform(.6,1.2)*np.exp(-((T-at)/w)**2)*(1 if near else .9)
    r=lp(rs.normal(size=N),130)*6+lp(rs.normal(size=N),320)*2.0*np.exp(-T*.9); flut=1+.5*lp(rs.normal(size=N),9)*30; x+=r*e*np.clip(flut,.2,2.2)*(.55 if near else .6); x*=np.minimum(1,(sec-T)/.6); x=np.tanh(x/np.abs(x).max()*1.9); globals().__setitem__('OUT',A); save(name,x,.92 if near else .62)
thunder('thunder_a',True,4.6,1); thunder('thunder_b',True,4.2,5); thunder('thunder_far',False,5.0,9)
rs=np.random.RandomState(4); x=np.concatenate([env(bp(nz(.16),250,2400),.02,14),env(bp(nz(.20),120,900),.004,16)*1.3]); save('dig',x,.55)
# an old song nobody finishes: the field of the great sword
OUT=A; loop('music_field',[(33,45,52,57),(33,45,53,57),(29,45,48,57),(31,43,50,59),(38,45,53,57),(33,45,52,60),(29,41,48,57),(28,44,47,52)],8,[(2.4,76,.55),(5.0,72,.45),(10.8,74,.5),(13.6,69,.45),(19.4,72,.55),(21.8,71,.4),(24.2,67,.45),(30.6,65,.5),(34.2,69,.5),(41.0,76,.45),(44.4,77,.4),(46.0,76,.35),(51.6,72,.5),(58.4,71,.45),(61.0,68,.45)],1.0,.46)
