"""All folders used by the art pipeline, relative to this file."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CONCEPT = os.path.join(ROOT, 'ConceptArt')
GAME = os.path.join(ROOT, 'Game')
CUT = os.path.join(HERE, '_build')          # intermediate files, safe to delete
VIEW = os.path.join(CUT, 'preview')         # contact sheets to look at
FONTS = os.path.join(HERE, 'fonts')
for d in (CUT, VIEW): os.makedirs(d, exist_ok=True)
