"""SW14. Replay the unchanged public SW09 program and bind the same observations."""
import json
import hashlib
import sys
from pathlib import Path
D = Path(__file__).resolve().parent
OLD = (D/"reference" if (D/"reference").exists() else D.parents[2])/"research/x6_qed/sw01_sw10_v1_0"
sys.path[:0]=[str(D),str(OLD)]
import blind
import bindung
import spur_a


def impulse(i, value):
    # Control flag illustrative only. SW09 recorded only target sign.
    ticks=[0]*8
    if value in ("+","-"):
        ticks[3]=1 << (2*(i%2)+int(value=="-"))
    elif value=="double":
        ticks[3]=3
    elif value=="invalid":
        ticks[0]=1
    elif value!="loss":
        raise ValueError(value)
    return 0,tuple(ticks)


def compare(run, n, original, exports, table, candidate, held_key, released_key):
    observed = bindung.read(run,n,original,exports,table)
    csv = blind.encode(["id","outcome"], [(row[4],) for row in observed])
    if type(candidate) is not bytes or candidate != csv:
        raise ValueError("unbound outcomes")
    if type(released_key) is not bytes or held_key != released_key:
        raise ValueError("key changed")
    return blind.score(held_key,csv,blind.digest(held_key),blind.digest(csv))


def replay():
    reference=json.loads((OLD/"blind.json").read_bytes())
    if blind.demo()!=reference:
        raise ValueError("SW09 source mismatch")
    labels=[row for _,row in sorted(enumerate(blind.schedule()),key=lambda pair:blind.digest(str(pair[0]).encode()))]
    key=blind.encode(["id","arm","state"],labels)
    report={}
    for run,case in enumerate(("dephased","signal","tie"),1):
        n=len(labels)
        registry=spur_a.register(run,n)
        values=[]
        for i,(arm,state) in enumerate(labels,1):
            perfect=(case=="signal" and arm=="XY") or (case=="tie" and arm in ("XY","AB"))
            values.append(state[1] if perfect or state[0]=="Z" else "+-"[hashlib.sha256(f"test{i}".encode()).digest()[0]%2])
        wave=tuple(impulse(i,v) for i,v in enumerate(values,1))
        original,table=bindung.seal(run,wave)
        if registry!=original[0]:
            raise ValueError("register")
        csv=blind.encode(["id","outcome"],[(v,) for v in values])
        out=compare(run,n,original,original,table,csv,key,key)
        if out["arms"]!=reference["scenarios"][case]["arms"] or out["numerical_criterion"]!=(case=="signal"):
            raise ValueError(case)
        report[case]={"trials":n,"accepted_by_SW09":out["numerical_criterion"],
                      "XY":out["arms"]["XY"],"streams":[blind.digest(b) for b in original],"table":blind.digest(table)}
        if case!="dephased":
            continue
        changes=[i for i,((a,s),v) in enumerate(zip(labels,values),1) if a=="XY" and s[1]!=v]
        for i in changes:
            values[i-1]=("loss","double","invalid")[i%3]
        altered=blind.encode(["id","outcome"],[(v,) for v in values])
        old=blind.score(key,altered,blind.digest(key),blind.digest(altered))
        if len(changes)!=2013 or old["arms"]!=reference["scenarios"]["selection"]["arms"] or not old["numerical_criterion"]:
            raise ValueError("old attack")
        fake,fake_table=bindung.seal(run,tuple(impulse(i,v) for i,v in enumerate(values,1)))
        blocked={}
        for name,exports,derived,proposed,released in (
                ("CSV",original,table,altered,key),("table",original,fake_table,altered,key),
                ("both_after",fake,fake_table,altered,key),("key",original,table,csv,key[::-1])):
            try:
                compare(run,n,original,exports,derived,proposed,key,released)
            except ValueError as e:
                blocked[name]=str(e)
            else:
                raise AssertionError(name)
        for idx in (1,2):
            one=list(original)
            one[idx]=fake[idx]
            try:
                bindung.close(run,n,tuple(one))
            except ValueError as e:
                blocked["before_"+str(idx)]=str(e)
            else:
                raise AssertionError("one path")
        # Outside M, even both stored originals can already be wrong.
        outside=compare(run,n,fake,fake,fake_table,altered,key,key)
        if not outside["numerical_criterion"]:
            raise AssertionError("common failure")
        report["selection"]={"changed":len(changes),"id_digest":blind.digest(str(changes).encode()),
                             "old_XY":old["arms"]["XY"],"blocked":blocked,
                             "outside_M_joint_before_positive":True}
    return report


if __name__=="__main__":
    print(json.dumps(replay(),indent=2,sort_keys=True))
