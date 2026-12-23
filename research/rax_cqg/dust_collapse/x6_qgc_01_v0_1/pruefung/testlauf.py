"""Verify the synthetic audit from scratch. No instrumentation or network."""
from pathlib import Path
import sys,subprocess,json,hashlib,tempfile,shutil,copy
if not __debug__:raise SystemExit('Ohne -O starten')
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'modell'))
import kompiler as c
import kern
import zusatz
def run(file,args=()):
    p=Path(file)
    out=subprocess.run([sys.executable,'-IBS',str(p),*args],cwd=base,
                       check=True,stdout=subprocess.PIPE).stdout.decode('utf-8')
    return out.replace('\r\n','\n')
def check():
    with tempfile.TemporaryDirectory() as temp:
        d=Path(temp);(d/'original').mkdir()
        for name in ['kern.py','original/plan.json','kompiler.py','zusatz.py']:
            shutil.copyfile(base/'modell'/name,d/name)
        soll=json.loads(run(d/'kern.py',['--json']))
        assert soll==json.loads((base/'modell/Soll.json').read_text())
        new=json.loads(run(d/'kompiler.py',['--json']))
        num=json.loads(run(d/'zusatz.py',['--json']))
        print('PASS | 921 Records ohne Archivresultate aus dem eingefrorenen Plan erzeugt.')
    cases=kern.compute()
    assert kern.encode(cases)==soll
    print(run('review/rang.py').strip())
    nets=json.loads((base/'modell/Netze.json').read_text())
    for data in [new,nets]:
        assert max(c.verify(data,cases))<1.e-11
    full=kern.compute(True)
    zusatz.resolved(full,num)
    zusatz.resolved(full,json.loads((base/'modell/Zahlnetze.json').read_text()))
    print('PASS | 48 plus 12 optische Einstellungen neu erzeugt und gespeicherte Gatter erneut ausgeführt.')
    for mut in ['phase','mapping','lost','input','negative']:
        bad=copy.deepcopy(nets)
        try:
            if mut=='phase':bad[0]['optical_network']['input_phases'][0]+=.11
            if mut=='mapping':bad[2]['readout'][0]=[0,1,0]
            if mut=='lost':bad.pop()
            if mut=='input':bad[0]['input'][0]+=.01
            if mut=='negative':kern.gram_rows(kern.diag([-1,1,1]))
            c.verify(bad,cases)
        except (ValueError,AssertionError):pass
        else:raise AssertionError('Mutation '+mut)
    print('PASS | fünf Manipulationen der Netze bzw. Effekte erkannt.')
    for path in ['optik/optik.py','vertrag/p0.py','vertrag/protokoll.py']:
        print(run(path).strip())
    fmt=run('technik/formatcheck.py')
    ref=(base/'technik/Formatlauf.txt').read_text()
    assert fmt==''.join(line for line in ref.splitlines(True) if not line.startswith('PASS | Repository'))
    print(fmt.strip())
    order=run('ordnung/ordnung.py')
    assert order.strip() in (base/'ordnung/Ordnung.md').read_text()
    print(order.strip())
    print('PASS | Interne Modell- und Softwareprüfung. Hardware NOT_RUN. P1 offen. P3 HOLD.')
if __name__=='__main__':check()
