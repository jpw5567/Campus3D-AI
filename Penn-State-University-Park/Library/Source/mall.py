"""Assemble the measured campus extensions and their collision data.
Run 'python mall.py' before 'python game.py'. For light baking see mall_bake.py.
"""
from pathlib import Path
import json,hashlib,importlib
base=Path(__file__).resolve().parent
buildings=[('botany',909,'Old Botany',40,22),('sparks',1103,'Sparks',60,53),('burrowes',1137,'Burrowes',70,68),('mcallister',825,'McAllister',80,45),
 ('henderson',988,'Henderson',90,57),('hub',1113,'HUB-Robeson',100,112),
 ('willard',1203,'Willard',110,76),('chandlee',555,'Chandlee',120,55),
 ('library',556,'Pattee & Paterno',130,126),('bbh',1042,'BBH',140,47),
 ('davey',456,'Davey',150,57),('pond',620,'Pond',160,56),
 ('steidle',1147,'Steidle',170,69),('katz',781,'Lewis Katz',180,83)]
def modules():
    for name,id,label,index,r in buildings:
        if (base/(name+'.py')).is_file():
            yield name,id,label,index,r,importlib.import_module(name)
def save():
    for name,id,label,index,r,m in modules():
        parts=m.make()
        assert all(index<=int(k.split()[0])<(60 if index==40 else index+10) for k in parts)
        print(label,sum(len(f) for o in parts.values() for v,f in o.values()),'triangles')
        (base/(name+'.json')).write_text(json.dumps(parts,ensure_ascii=False,separators=(',',':')),encoding='utf8')
def load():
    extra=[]
    for name,id,label,index,r,m in modules():
        file=base/(name+'.json')
        if not file.exists():continue
        if name!='botany':m.make()
        raw=file.read_bytes()
        ao=base/(name+'-ao.json')
        bake=json.loads(ao.read_bytes()) if ao.exists() else {}
        if bake.get('hash')!=hashlib.sha256(raw).hexdigest():bake={}
        opt=lambda n:getattr(m,n,[])
        extra.append(dict(name=name,id=id,label=label,n=index,r=r,x=m.X,z=m.Z,a=m.A,shots=opt('SHOTS'),texts=opt('TEXTS'),rails=opt('RAILS'),solids=opt('SOLIDS'),routes=opt('ROUTES'),lamp=opt('LAMP'),entry=opt('ENTRANCE'),parts=json.loads(raw),levels=bake.get('levels','')))
    return extra
if __name__=='__main__':save()
