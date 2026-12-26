"""Rebuild every generated asset from ConceptArt into Game/assets.
Needs Python 3 with numpy, pillow, scipy, opencv-python, PyMaxflow, and ffmpeg for the music.
Usage: python build_all.py            everything
       python build_all.py gorath     only the figures whose name contains the text, then pack"""
import subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
def run(*a):
    print('>', *a); subprocess.run([sys.executable, *a], cwd=here, check=True)
if len(sys.argv) > 1 and any(k in sys.argv[1] for k in ('ogre', 'gorath', 'raider', 'brute', 'palace')):
    run('figs.py'); run('build_ogres.py', sys.argv[1].replace('ogre_', '').replace('ogre', ''))
elif len(sys.argv) > 1:
    sys.path.insert(0, here)
    from rigs import R
    from paths import CUT
    run('figs.py'); run('build_figs.py', os.path.join(CUT, 'fig'), *[n for n in R if sys.argv[1] in n]); run('assemble.py')
else:
    from paths import CUT
    run('figs.py'); run('build_figs.py', os.path.join(CUT, 'fig'))
    for s in ('build_items.py', 'build_menu.py', 'build_room.py', 'build_fx.py', 'build_audio.py', 'assemble.py', 'build_ogres.py'): run(s)
    subprocess.run([sys.executable, 'build_opening.py'], cwd=os.path.join(here, '..', 'pixel_kit'), check=True)      # the opening scene
    subprocess.run([sys.executable, 'build_title.py'], cwd=os.path.join(here, '..', 'pixel_kit'), check=True)      # the start screen
    subprocess.run([sys.executable, 'build_village.py'], cwd=os.path.join(here, '..', 'pixel_kit'), check=True)      # level 1, first place, and the houses
    subprocess.run([sys.executable, 'build_ruins.py'], cwd=os.path.join(here, '..', 'pixel_kit'), check=True)      # level 1, second place
    subprocess.run([sys.executable, 'build_keep.py'], cwd=os.path.join(here, '..', 'pixel_kit'), check=True)      # level 1, third place
    subprocess.run([sys.executable, 'world_map.py'], cwd=os.path.join(here, '..', 'pixel_kit'), check=True)      # the map with the five islands
    for more in ('build_warden.py', 'build_armor.py', 'build_people.py'): subprocess.run([sys.executable, more], cwd=here, check=True)      # the armor set and the villagers of the quests, after assemble.py
