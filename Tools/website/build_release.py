"""Builds the game for other people.
python build_release.py <godot> main    the main game: Builds/Release/AshesOfEternity.exe. The website stays as it is.
python build_release.py <godot> beta    the beta: Builds/Beta/AshesOfEternity_Beta.exe and the browser game in Website/game.
The beta says thank you at the end and has a save of its own (feature "beta", Game.is_beta())."""
import os,sys,gzip,json,subprocess
if len(sys.argv)<3 or sys.argv[2] not in('main','beta'): sys.exit(__doc__)
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.normpath(os.path.join(H,'..','..')); G=os.path.join(R,'Game'); W=os.path.join(R,'Website','game'); godot=sys.argv[1]
run=lambda *a:print('\n'.join(l for l in subprocess.run([godot,'--headless','--path',G,*a],capture_output=True,text=True).stderr.split('\n') if 'ERROR' in l or 'WARN' in l)[:3000])
def exe(preset,folder,name):
    d=os.path.join(R,'Builds',folder); os.makedirs(d,exist_ok=True); run('--export-release',preset,os.path.join(d,name)); print(folder,name,round(os.path.getsize(os.path.join(d,name))/1048576),'MB')
def browser():
    os.makedirs(W,exist_ok=True); run('--export-release','Beta (browser)',os.path.join(W,'index.html'))
    # the page of the website starts the game itself, so the page and the pictures of Godot are not needed
    for f in os.listdir(W):
        if f not in('index.js','index.wasm','index.pck','index.audio.worklet.js','index.audio.position.worklet.js','LICENSE-Godot.txt'): os.remove(os.path.join(W,f))
    s={f:os.path.getsize(os.path.join(W,f)) for f in('index.pck','index.wasm')}
    open(os.path.join(W,'index.wasm.packed'),'wb').write(gzip.compress(open(os.path.join(W,'index.wasm'),'rb').read(),9,mtime=0)); os.remove(os.path.join(W,'index.wasm'))
    open(os.path.join(W,'info.js'),'w').write('// Made by Tools/website/build_release.py: sizes for the loading bar\nwindow.GAME_INFO = '+json.dumps(dict(files=s))+';\n')
    big=[f for f in os.listdir(W) if os.path.getsize(os.path.join(W,f))>25*1048576]
    if big: print('TOO BIG for Cloudflare Pages (25 MiB for one file):',big)
    print({f:round(os.path.getsize(os.path.join(W,f))/1048576,1) for f in sorted(os.listdir(W))})
if sys.argv[2]=='main': exe('Main game (Windows)','Release','AshesOfEternity.exe')
else: exe('Beta (Windows)','Beta','AshesOfEternity_Beta.exe'); browser()
