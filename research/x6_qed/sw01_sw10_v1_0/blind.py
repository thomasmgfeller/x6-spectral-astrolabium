"""SW09. See Blindplan.md for custody, statistical model and non-software gates."""
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import random
import sys

ARMS = ("XY", "AB", "BA", "mix", "dephase", "IZ")
STATES = [p+s for p in "XYZ" for s in "+-"]
N = 1000
COUNT = len(ARMS)*len(STATES)*N
FIELDS = ("+", "-", "loss", "double", "invalid")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(header, rows):
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    writer.writerows((i, *row) for i, row in enumerate(rows, 1))
    return stream.getvalue().encode("ascii")


def decode(data, header):
    rows = csv.reader(io.StringIO(data.decode("ascii")), strict=True)
    if next(rows, None) != header:
        raise ValueError("header")
    result = []
    for i, row in enumerate(rows, 1):
        if len(row) != len(header) or row[0] != str(i):
            raise ValueError("ID or width")
        result.append(tuple(row[1:]))
    if len(result) != COUNT:
        raise ValueError("incomplete or extra trials")
    return result


def schedule():
    return [(a,s) for a in ARMS for s in STATES]*N


def plan(folder):
    folder.mkdir(mode=0o700, exist_ok=False)
    rows = schedule()
    random.SystemRandom().shuffle(rows)
    key = encode(["id","arm","state"], rows)
    (folder/"key.csv").write_bytes(key)
    (folder/"commit.txt").write_text(digest(key)+"\n", encoding="ascii")
    return {"key_sha256": digest(key), "trials": COUNT}


def outcomes(data):
    rows = decode(data, ["id","outcome"])
    if any(v not in FIELDS for v, in rows):
        raise ValueError("unknown measurement")
    return rows


def score(key, data, key_hash, data_hash):
    if digest(key) != key_hash or digest(data) != data_hash:
        raise ValueError("hash mismatch")
    labels = decode(key, ["id","arm","state"])
    if Counter(labels) != Counter(schedule()):
        raise ValueError("balance")
    bins = {a: Counter() for a in ARMS}
    for (a,s),(v,) in zip(labels, outcomes(data)):
        bins[a][("hit" if v == s[1] else "wrong") if v in ("+","-") else v] += 1
    report = {}
    for a,c in bins.items():
        n = sum(c.values())
        valid = c["hit"]+c["wrong"]
        points = 2*c["hit"] + n-valid
        # Doubled points, integer margin 0.024 * 2 * 6000.
        bound = max(0,min(2*n,points + (-288 if a == "XY" else 288)))
        report[a] = dict(counts=dict(c), trials=n, accepted=valid, hits=c["hit"],
                         twice_score=points, bound_numerator=bound, denominator=2*n,
                         conditional=[c["hit"],valid] if valid else None)
    low = report["XY"]["bound_numerator"]
    upper = max(report[a]["bound_numerator"] for a in ARMS[1:])
    # Added diagnostic after the selection attack. Never replaces the original endpoint.
    strict = 2*report["XY"]["hits"] - 288
    return dict(arms=report, numerical_criterion=3*low>4*n and low>upper,
                exploratory_hits_only=3*strict>4*n and strict>upper,
                physical_claim="NOT_ASSESSED")


def demo():
    rows = sorted(enumerate(schedule()),key=lambda pair:digest(str(pair[0]).encode()))
    labels = [row for _,row in rows]
    key = encode(["id","arm","state"],labels)
    results = {}
    for scenario in ("signal","dephased","selection","tie"):
        measurements = []
        for i,(a,s) in enumerate(labels,1):
            perfect = (a=="XY" and scenario=="signal") or (a in ("XY","AB") and scenario=="tie")
            val = s[1] if perfect or s[0]=="Z" else "+-"[hashlib.sha256(f"test{i}".encode()).digest()[0]%2]
            if scenario=="selection" and a=="XY" and val!=s[1]:
                val = ("loss","double","invalid")[i%3]
            measurements.append((val,))
        data = encode(["id","outcome"], measurements)
        out = score(key,data,digest(key),digest(data))
        # Keep the observed false positive as a regression test.
        out["original_expectation"] = scenario=="signal"
        out["independent_capture_by_construction"] = scenario!="selection"
        if out["numerical_criterion"] != (scenario in ("signal","selection")):
            raise AssertionError(scenario)
        if out["exploratory_hits_only"] != (scenario=="signal"):
            raise AssertionError(scenario)
        results[scenario] = out
    bad = labels.copy()
    bad[0] = (bad[0][0], "X+" if bad[0][1]!="X+" else "Y+")
    malformed = encode(["id","arm","state"],bad)
    broken = {"duplicate":data.replace(b"\n2,",b"\n1,",1),
              "missing":data[:data.rfind(b"\n",0,-1)+1],
              "illegal":data.replace(b"\n1,",b"\n1,?",1)}
    tests = [(name,key,d,digest(key),digest(d)) for name,d in broken.items()]
    tests += [("key",key,data,"wrong",digest(data)),("capture",key,data,digest(key),"wrong"),
              ("imbalance",malformed,data,digest(malformed),digest(data))]
    rejected = []
    for name,*args in tests:
        try:
            score(*args)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError(name)
    return dict(synthetic=True, scenarios=results, rejected=rejected)


def main(args):
    if not args or args == ["demo"]:
        return demo()
    if len(args)==2 and args[0]=="plan":
        return plan(Path(args[1]))
    if len(args)==2 and args[0]=="lock":
        data = Path(args[1]).read_bytes()
        outcomes(data)
        return {"measurement_sha256":digest(data)}
    if len(args)==5 and args[0]=="score":
        return score(Path(args[1]).read_bytes(),Path(args[2]).read_bytes(),*args[3:])
    raise SystemExit("demo | plan NEWDIR | lock DATA | score KEY DATA KEYHASH DATAHASH")


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1:]), sort_keys=True,indent=2))
