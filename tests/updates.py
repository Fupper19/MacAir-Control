from pathlib import Path
import tempfile,hashlib,runpy,json
from unittest.mock import patch
m=runpy.run_path('package/usr/lib/macair/updates.py')
g=m['latest'].__globals__
assert m['due'](1,86401) and not m['due'](1,86400)
assert m['version']('5.10')>m['version']('5.9')
v=m['CURRENT']
name=f'MacAir-Control-{v}.deb'
data=Path(name).read_bytes()
checksum=Path('SHA256SUMS-'+v).read_bytes()
info=dict(tag_name='v'+v,draft=False,prerelease=False,assets=[dict(name=x,state='uploaded') for x in (name,'SHA256SUMS-'+v)])
def fetch(url,limit):
    if url==g['API']: return json.dumps(info).encode()
    return data if url.endswith('.deb') else checksum
with tempfile.TemporaryDirectory() as d,patch.dict(g,fetch=fetch):
    assert m['latest']() is None
    g['CURRENT']='5.1'
    info['prerelease']=True
    assert m['latest']() is None
    info['prerelease']=False
    assert m['latest']()==v
    assert m['download'](v,Path(d)).read_bytes()==data
    data+=b'damaged'
    try: m['download'](v,Path(d))
    except ValueError as ex: assert str(ex)=='checksum'
    else: raise AssertionError('damaged package accepted')
print('Update checks passed')
