from pathlib import Path
import tempfile,runpy,json,ast
from unittest.mock import patch
ui=ast.parse(Path('package/usr/bin/macair-temperatur').read_text())
langs=json.loads(Path('package/usr/lib/macair/i18n.json').read_text())
for x in ast.walk(ui):
 if isinstance(x,ast.Call) and getattr(x.func,'id','')=='tr' and isinstance(x.args[0],ast.Constant): assert x.args[0].value in langs,x.args[0].value
for kind,model,count in [('target','MacBookAir9,1',1),('manual','MacBookAir5,2',1),('manual','MacBookPro9,1',2),('pwm','MacBook7,1',1),('pwm','MacBookPro11,3',2)]:
 with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    f=runpy.run_path('package/usr/lib/macair/fan')['main'].__globals__
    f.update(root=root,model=root/'model',active=root/'active',lock=root/'lock')
    f['parameter']=root/'fan_control'
    f['model'].write_text(model)
    d=root/'hwmon1'
    d.mkdir()
    if kind=='manual':
        d=d/'device'
        d.mkdir()
    (d/'name').write_text('macsmc_hwmon' if kind=='target' else 'applesmc')
    cpu=root/'hwmon0'
    cpu.mkdir()
    (cpu/'name').write_text('coretemp')
    temp=cpu/'temp1_input'
    tags=[]
    for i in range(1,count+1):
        base='fan%d_'%i
        top=5500+500*i
        for key,value in [('min',1800),('max',top),('input',2000)]: (d/(base+key)).write_text(str(value))
        target=d/(base+('output' if kind=='manual' else 'target'))
        target.write_text('2000')
        mode=d/(base+'manual' if kind=='manual' else 'pwm%d_enable'%i) if kind!='target' else target
        auto='2' if kind=='pwm' else '0'
        mode.write_text(auto)
        tags.append((target,top,mode,auto))
    assert f['limit'](f['detect']())==6000
    for action in ['max','boost5','boost15','boost30','smart','loss']:
        temp.write_text('90000')
        clock=[0]
        def wait(a,b,c,delay):
            if delay:
                for target,top,mode,auto in tags:
                    if clock[0]==0:
                        assert target.read_text().strip()==str(top)
                        if target!=mode: assert mode.read_text().strip()=='1'
                    else: assert mode.read_text().strip()==auto
                clock[0]+=dict(boost5=300,boost15=900,boost30=1800).get(action,1)
                if action=='loss':temp.unlink()
                if action=='smart':temp.write_text('75000')
            assert clock[0]<=1800
            return ([0] if (action=='max' and clock[0] or action=='smart' and clock[0]==2) else [],[],[])
        with patch('select.select',wait),patch('time.clock_gettime',lambda *_:clock[0]):
            try:
                f['main']('max' if action=='loss' else action)
                assert action!='loss'
            except SystemExit as e: assert action=='loss' and e.code==7
        assert all(m.read_text().strip()==a for _,_,m,a in tags)
    (d/'fan1_max').write_text('99999')
    assert not f['limit'](d)
    print(model,kind,count,'passed')
    if kind=='target':
        import errno
        (d/'fan1_max').write_text('6000')
        temp.write_text('65000')
        with patch('time.sleep'),patch.dict(f,put=lambda *_: (_ for _ in ()).throw(OSError(errno.EOPNOTSUPP,'unsupported'))):
            for action,code in [('max',9),('auto',5)]:
                try: f['main'](action)
                except SystemExit as exc: assert exc.code==code
                else: assert False
            assert not f['active'].exists()
        with patch('time.sleep'),patch.dict(f,put=__import__('unittest.mock').mock.Mock(side_effect=[OSError(),OSError(),OSError(),None])):
            f['main']('auto')
        with patch.object(Path,'unlink',side_effect=PermissionError()):
            try: f['main']('auto')
            except SystemExit as exc: assert exc.code==10
            else: assert False
        with patch.dict(f,driver_off=lambda p:True):
            try: f['main']('max')
            except SystemExit as exc: assert exc.code==12
            else: assert False
        print('Recovery tests passed')
        param=f['parameter']
        param.write_text('N')
        initial=target.read_text()
        assert f['driver_off'](d)
        f['main']('enable')
        assert param.read_text().strip()=='Y' and not f['driver_off'](d)
        assert target.read_text()==initial
        param.write_text('N')
        f['active'].write_text('busy')
        try: f['main']('enable')
        except SystemExit as exc: assert exc.code==3
        else: assert False
        assert param.read_text()=='N'
        with patch('time.clock_gettime',return_value=10):
            assert f['remaining']('1|310')=='05:00'
            assert f['remaining']('1|9')=='00:00'
        print('Activation and countdown passed')
        import subprocess,sys,time
        f['active'].unlink()
        param.write_text('Y')
        code="""import runpy,sys
from pathlib import Path
r=Path(sys.argv[1])
g=runpy.run_path('package/usr/lib/macair/fan')['main'].__globals__
g.update(root=r,model=r/'model',lock=r/'lock',active=r/'active',parameter=r/'fan_control')
g['main']('boost5')
"""
        with subprocess.Popen([sys.executable,'-c',code,str(root)],stdin=subprocess.PIPE) as proc:
            for j in range(100):
                if target.read_text().strip()=='6000': break
                time.sleep(.02)
            assert target.read_text().strip()=='6000'
            assert '|' in f['active'].read_text()
            proc.stdin.close()
            assert proc.wait(timeout=4)==0
            assert not f['active'].exists() and target.read_text().strip()=='0'
            print('Pipe close restored simulated automatic control')
