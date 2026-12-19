"""Run inside Blender. Reuse the AO bake only on an exact match of mesh hashes."""
from pathlib import Path
import json,hashlib,sys
here=Path(__file__).resolve().parent
script=(here/'botany_bake.py').read_text(encoding='utf-8-sig')
for name in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['botany','sparks','burrowes','mcallister','henderson','hub','willard','chandlee','library','bbh','davey','pond','steidle','katz']:
    src=here/(name+'.json')
    ao=here/(name+'-ao.json')
    if not src.exists():continue
    if ao.exists() and json.loads(ao.read_bytes())['hash']==hashlib.sha256(src.read_bytes()).hexdigest():continue
    print('Occlusion',name,flush=True)
    exec(compile(script.replace('botany',name),str(here/'botany_bake.py'),'exec'),dict(__file__=__file__))
