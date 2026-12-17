"""Check user-supplied sets and collect their shared firmware in the private build."""
from pathlib import Path
import hashlib,json,zipfile,sys
base=Path(__file__).resolve().parent
root=Path(sys.argv[1])
out=base/'private'/'roms'
out.mkdir(exist_ok=True,parents=True)
chips=json.loads((base/'chips.json').read_text())
shared={}
for game in ('winrun','winrungp','winrun91','namcoc65'):
    source=root/(game+'.zip')
    if game=='namcoc65' and not source.exists():
        continue
    with zipfile.ZipFile(source) as z:
        for fn,digest in chips['namcoc65'].items():
            if fn in z.namelist() and z.getinfo(fn).file_size<=32768:
                data=z.read(fn)
                if hashlib.sha256(data).hexdigest()==digest: shared[fn]=data
        if game=='namcoc65': continue
        with zipfile.ZipFile(out/source.name,'w') as dest:
            for fn,digest in chips[game].items():
                if z.getinfo(fn).file_size>2097152: raise ValueError(fn)
                data=z.read(fn)
                if hashlib.sha256(data).hexdigest()!=digest:
                    raise ValueError(f'Unexpected {game} chip {fn}')
                dest.writestr(fn,data)
        print(game,len(chips[game]),'verified')
if set(shared)!=set(chips['namcoc65']):
    sys.exit('Shared chips missing or invalid. Provide your own namcoc65.zip.')
with zipfile.ZipFile(out/'namcoc65.zip','w') as z:
    for fn,data in shared.items():z.writestr(fn,data)
print('Shared firmware verified')
