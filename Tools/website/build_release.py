"""Makes the public version of the game (only island 1): the browser game in Website/game and, with "windows", an exe in Builds/Release.
python build_release.py [path to godot] [windows]"""
import os,sys,gzip,json,subprocess
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.normpath(os.path.join(H,'..','..','Game')); W=os.path.normpath(os.path.join(H,'..','..','Website','game')); godot=sys.argv[1] if len(sys.argv)>1 else 'godot'
os.makedirs(W,exist_ok=True); run=lambda *a:print('\n'.join(l for l in subprocess.run([godot,'--headless','--path',G,*a],capture_output=True,text=True).stderr.split('\n') if 'ERROR' in l or 'WARN' in l)[:3000])
run('--export-release','Island 1 (browser)',os.path.join(W,'index.html'))
# the page of the website starts the game itself, so the page and the pictures of Godot are not needed
for f in os.listdir(W):
    if f not in('index.js','index.wasm','index.pck','index.audio.worklet.js','index.audio.position.worklet.js','LICENSE-Godot.txt'): os.remove(os.path.join(W,f))
s={f:os.path.getsize(os.path.join(W,f)) for f in('index.pck','index.wasm')}
open(os.path.join(W,'index.wasm.packed'),'wb').write(gzip.compress(open(os.path.join(W,'index.wasm'),'rb').read(),9,mtime=0)); os.remove(os.path.join(W,'index.wasm'))
open(os.path.join(W,'info.js'),'w').write('// Made by Tools/website/build_release.py: sizes for the loading bar\nwindow.GAME_INFO = '+json.dumps(dict(files=s))+';\n')
big=[f for f in os.listdir(W) if os.path.getsize(os.path.join(W,f))>25*1048576]
if big: print('TOO BIG for Cloudflare Pages (25 MiB for one file):',big)
print({f:round(os.path.getsize(os.path.join(W,f))/1048576,1) for f in sorted(os.listdir(W))})
if 'windows' in sys.argv: os.makedirs(os.path.join(G,'..','Builds','Release'),exist_ok=True); run('--export-release','Island 1 (Windows)',os.path.join(G,'..','Builds','Release','AshesOfEternity.exe')); print(os.listdir(os.path.join(G,'..','Builds','Release')))
