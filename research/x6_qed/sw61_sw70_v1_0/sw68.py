"""ECP5 LUT netlist replay. Supply raw Yosys JSON to check a new synthesis."""
from pathlib import Path
import hashlib
import json
import sys


def compact(path):
    data = json.loads(path.read_bytes())
    top = data['modules']['sw68']
    cells = []
    for cell in top['cells'].values():
        assert cell['type'] == 'LUT4'
        init = int(cell['parameters']['INIT'], 2)
        cells.append([cell['connections'][k][0] for k in 'ZABCD']+[init])
    return dict(ports=top['ports'],cells=sorted(cells),yosys=data['creator'].split(',')[0]+')')


def proof(net):
    p = net['ports']
    assert set(p)=={'a_code','a_wire','c_before','c_bits','c_after'}
    for name,n in zip(('a_code','a_wire','c_before','c_bits','c_after'),(240,80,15,20,15)):
        assert len(p[name]['bits'])==n
        assert p[name]['direction']==('output' if name in ('a_wire','c_after') else 'input')
    ports = {name:v['bits'] for name,v in p.items()}
    lut = {z:(pins,value) for z,*pins,value in net['cells']}
    assert len(lut)==len(net['cells'])
    inputs = ports['a_code']+ports['c_before']+ports['c_bits']
    assert len(set(inputs))==275 and not set(inputs)&lut.keys()
    used = [set(),set()]
    depth = {}
    def verify(kind,src,dst,reference):
        for term in range(1<<len(src)):
            inp = {bit:(term>>i)&1 for i,bit in enumerate(src)}
            inp.update({'0':0,'1':1})
            def value(z):
                if z in inp:
                    return inp[z]
                pins,table = lut[z]  # no other inputs allowed
                used[kind].add(z)
                address = sum(value(x)<<j for j,x in enumerate(pins))
                depth[z] = 1+max(depth.get(x,0) for x in pins)
                return (table >> address) & 1
            result = sum(value(z)<<i for i,z in enumerate(dst))
            assert result==reference(term), (kind,src,dst,term,result,reference(term))
    def run(t):
        length,bad,bits = t&3,bool(t&4),t>>3
        for i in range(4):
            if bits&(1<<i):
                length += 1
                bad |= length>3
            else:
                bad |= length==1
                length = 0
        return min(3,length)+4*bad
    for i in range(40):
        first = 8*(i//4)+6-2*(i%4)
        verify(0,ports['a_code'][6*i:6*i+6],ports['a_wire'][first:first+2],
               lambda n:(n>1)+(n>35)+(n>39))
    for j in range(5):
        src = ports['c_before'][j*3:j*3+3]+ports['c_bits'][j*4:j*4+4]
        verify(1,src,ports['c_after'][j*3:j*3+3],run)
    assert not used[0]&used[1] and used[0]|used[1]==lut.keys()
    return dict(yosys=net['yosys'],LUT4=len(lut),A_LUT4=len(used[0]),C_LUT4=len(used[1]),
                depth=[max(depth[x] for x in group) for group in used],
                A_cases=40*64,C_cases=5*128,all_match=True)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    folder = Path(__file__).resolve().parent
    target = folder/'sw68_net.json'
    if len(sys.argv)>1:
        net = compact(Path(sys.argv[1]))
        report = proof(net)
        if '--save' in sys.argv:
            target.write_text(json.dumps(net,separators=(',',':'))+'\n')
        else:
            assert net==json.loads(target.read_bytes())
    else:
        report = proof(json.loads(target.read_bytes()))
    for f in (folder/'sw68.v',target):
        report[f.name] = hashlib.sha256(f.read_bytes()).hexdigest()
    print(json.dumps(report,sort_keys=True,indent=2))
