from pathlib import Path
import tempfile,runpy,ast,json
from unittest.mock import patch,Mock
m=runpy.run_path('package/usr/lib/macair/fan')['main']
g=m.__globals__
with tempfile.TemporaryDirectory() as d:
 r=Path(d)
 g.update(root=r,model=r/'model',active=r/'active',lock=r/'lock')
 g['model'].write_text('MacBookAir9,1')
 p=r/'hwmon4'
 p.mkdir()
 for k,v in dict(name='macsmc_hwmon',fan1_min='2700',fan1_max='8000',fan1_target='2700',fan1_input='2652').items(): (p/k).write_text(v)
 for mode,temps,expected in [('smart',[60,85,81,75],[8000,0,0]),('5000',[50,80,74,70],[5000,8000,0]),('8000',[90],[8000,0])]:
  with patch.dict(g,temperature=Mock(side_effect=temps),write=Mock(wraps=g['write'])),patch('select.select',side_effect=[([],[],[])]*(2*len(temps))+[([0],[],[])]):
   m(mode)
   assert [c.args[1] for c in g['write'].call_args_list]==expected
   assert not g['active'].exists()
 with patch('select.select',return_value=([],[],[])),patch('time.clock_gettime',side_effect=[0,1,301]),patch.dict(g,temperature=lambda:68):
  m('5000')
 assert g['read'](p/'fan1_target')=='0'
 for val in ['2699','8001','bad']:
  try: m(val)
  except SystemExit as e: assert e.code==2
  else: raise Exception()
 g['model'].write_text('MacBookPro16,1')
 assert g['limit'](p)==0
 data=json.loads(Path('package/usr/lib/macair/i18n.json').read_text())
 src=Path('package/usr/bin/macair-temperatur').read_text()
 compile(src,'app','exec')
 for node in ast.walk(ast.parse(src)):
  if isinstance(node,ast.Call) and getattr(node.func,'id','')=='tr':
   assert len(data[node.args[0].value])==2
 print('Fan and translation checks passed')
