"""SW19. End-to-end digital simulation of single-qubit Pauli projections."""
from pathlib import Path
import hashlib
import json
import random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bindung
import fpga
import spur_a
import statistik

ARMS = ("XY","AB","BA","mix","dephase","IZ")
N = 36000
PROFILES = {"ideal":(0,1,1,0,0,0), "moderate":(.03,.97,.95,.005,.01,.005),
            "strong":(.03,.97,.55,.005,.01,.005)}


def key(run):
    labels = [(a,p+s) for a in ARMS for p in "XYZ" for s in "+-"]*1000
    return tuple(labels[i] for i in sorted(range(N),key=lambda j:
                 hashlib.sha256(f"source/{run}/{j}".encode()).digest()))


def source_and_detector(plan,profile,run):
    e,s,eta,d,m,b=profile
    draw = random.Random(190000+run).random
    trace=[]
    for arm,state in plan:
        # a,b are independent X/Y choices (I/Z in IZ). In either order the
        # target acquires at most a Z up to phase. No error flag enters recovery.
        left,right = draw()<.5,draw()<.5
        z = left ^ right
        if arm=="XY":
            flag=z
        elif arm=="IZ":
            flag=False
        else:
            # X readout of a fixed or incoherent route. Route orientation
            # changes only a global phase in these ordered trajectories.
            flag=draw()<.5
        flag ^= draw()<e
        output = (state[1]=="-") ^ ((z ^ flag) and state[0]!="Z")
        if draw()>=s:
            output=draw()<.5
        if draw()<m:
            output=draw()<.5
        output ^= draw()<b
        bits=[0]*8
        if draw()<eta:
            bits[3]=1<<(2*flag+output)
        if draw()<d:
            bits[4]=1<<int(draw()*4)
        trace.append((0,tuple(bits)))
    return tuple(trace)


def frame(run,raw):
    return tuple(fpga.encode(run,k,v) for k,v in zip("AB",raw[1:]))


def unpack(run,registry,pair):
    if type(pair) is not tuple or len(pair)!=2:
        raise ValueError("two paths required")
    return (registry,)+(tuple(fpga.decode(run,k,v) for k,v in zip("AB",pair)))


def require_block(fn,*args):
    try:
        fn(*args)
    except ValueError as err:
        return str(err)
    raise AssertionError("undetected change")


def score_locked(run,stored,wire,table,frozen,reveal):
    rows=bindung.read(run,N,stored,unpack(run,stored[0],wire),table)
    if frozen!=tuple(reveal):
        raise ValueError("key mismatch")
    return statistik.score(list(frozen),[row[-1] for row in rows])


def simulate(run,name):
    frozen=key(run)
    ledger=spur_a.register(run,N)
    raw_wave=source_and_detector(frozen,PROFILES[name],run)
    pair=frame(run,bindung.capture(run,raw_wave))
    original=unpack(run,ledger,pair)
    table=bindung.close(run,N,original)
    result=score_locked(run,original,pair,table,frozen,frozen)
    if result["pass"]!=(name!="strong"):
        raise AssertionError(name)
    report=dict(stats=result, wire_bytes=list(map(len,pair)),
                transport_sha256=[hashlib.sha256(p).hexdigest() for p in pair],
                labels_sha256=hashlib.sha256(json.dumps(frozen).encode()).hexdigest(),
                table_sha256=hashlib.sha256(table).hexdigest())
    if name=="ideal":
        # Suppress pulse on common input, re-encode including CRC.
        changed=((0,(0,)*8),)+raw_wave[1:]
        both=frame(run,bindung.capture(run,changed))
        single=unpack(run,ledger,(pair[0],both[1]))
        alt=unpack(run,ledger,both)
        alternate_table=bindung.close(run,N,alt)
        report["attacks"]={
            "one_path_before":require_block(bindung.close,run,N,single),
            "joint_after":require_block(score_locked,run,original,both,alternate_table,frozen,frozen),
            "wrong_key":require_block(score_locked,run,original,pair,table,frozen,frozen[::-1]),
            "absent_path":require_block(unpack,run,ledger,pair[:1])}
        rows=bindung.read(run,N,alt,alt,alternate_table)
        if rows[0][-1]!="loss" or table==alternate_table:
            raise AssertionError("common input")
        report["outside_M"]="common pulse deletion accepted as loss"
    return report


if __name__=="__main__":
    print(json.dumps({k:simulate(191+i,k) for i,k in enumerate(PROFILES)},sort_keys=True,indent=2))
