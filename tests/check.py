from pathlib import Path
import tempfile,runpy,ast,json
from unittest.mock import patch,Mock
m=runpy.run_path('package/usr/lib/macair/fan')['main']
g=m.__globals__
with tempfile.TemporaryDirectory() as d:
 r=Path(d)
 g.update(root=r,parameter=r/'fan_control',model=r/'model',active=r/'active',lock=r/'lock')
 g['model'].write_text('MacBookAir9,1')
 p=r/'hwmon4'
 p.mkdir()
 for k,v in dict(name='macsmc_hwmon',fan1_min='2700',fan1_max='8000',fan1_target='2700',fan1_input='2652').items(): (p/k).write_text(v)
 for mode,temps,expected in [('smart',[60,85,81,75],[8000,0,0]),('5000',[50,80,74,70],[5000,8000,0]),('8000',[90],[8000,0])]:
  with patch.dict(g,temperature=Mock(side_effect=[temps[0]]+temps),put=Mock(wraps=g['put'])),patch('select.select',side_effect=[([],[],[])]*(2*len(temps))+[([0],[],[])]):
   m(mode)
   assert [c.args[1] for c in g['put'].call_args_list]==[0]+expected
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

with tempfile.TemporaryDirectory() as d:
 r=Path(d)
 g.update(root=r,parameter=r/'fan_control',thermal=r/'thermal',model=r/'model',active=r/'active',lock=r/'lock')
 p=r/'hwmon7'
 p.mkdir()
 for k,v in dict(name='macsmc_hwmon',fan1_target='2700',fan1_input='2652').items():
  (p/k).write_text(v)
 for model,lo,hi in [('MacBookAir8,1',2100,7600),('MacBookAir8,2',2400,7900),('MacBookAir9,1',2700,8000)]:
  g['model'].write_text(model)
  (p/'fan1_min').write_text(str(lo))
  (p/'fan1_max').write_text(str(hi))
  assert g['limit'](g['detect']())==hi
  with patch.dict(g,temperature=lambda:86,put=Mock(wraps=g['put'])),patch('select.select',side_effect=[([],[],[]),([],[],[]),([0],[],[])]):
   m('smart')
   assert [c.args[1] for c in g['put'].call_args_list]==[0,hi,0]
  for bad in [str(lo-1),str(hi+1)]:
   try: m(bad)
   except SystemExit as error: assert error.code==2
   else: raise AssertionError(bad)
 (p/'fan1_target').chmod(0o444)
 assert g['limit'](p)==0
 (p/'fan1_target').chmod(0o644)
 (p/'fan2_input').touch()
 assert g['limit'](p)==0
 (p/'fan2_input').unlink()
 (p/'fan1_min').write_text('0')
 assert g['limit'](p)==0
 (p/'fan1_min').write_text('2700')
 g['model'].write_text('MacBookAir10,1')
 assert g['limit'](p)==0 and g['monitor']()[0] is None
 (p/'temp1_input').write_text('49000')
 (p/'temp1_label').write_text('CPU core 1')
 assert g['monitor']()==(49,'CPU core 1') and g['temperature']() is None
 z=r/'thermal/thermal_zone0'
 z.mkdir(parents=True)
 (z/'type').write_text('soc')
 (z/'temp').write_text('51000')
 assert g['monitor']()==(51,'soc')
 print('Intel profiles, read-only fallback and SoC sensors passed')
