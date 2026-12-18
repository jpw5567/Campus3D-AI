"""Create source JSON for the two linked Blender exporters, in a new directory."""
from pathlib import Path
import json, shutil, argparse
import creamery_shell, hub_shell
if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder', type=Path)
    d=p.parse_args().folder
    d.mkdir(parents=True,exist_ok=False)
    for name,mod in [('creamery',creamery_shell),('hub',hub_shell)]:
        path=d/(name+'-model.json')
        path.write_text(json.dumps(mod.make(),separators=(',',':'),ensure_ascii=False,allow_nan=False),'utf8')
        print(path)
    for name in ('context.json','view-heights.json'):
        shutil.copyfile(Path(__file__).with_name(name),d/name)
