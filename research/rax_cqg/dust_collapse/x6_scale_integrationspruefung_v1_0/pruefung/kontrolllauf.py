"""Führt ausgewählte publizierte Routinen nur aus einem lokalen, per SHA-256 geprüften Git-Stand aus."""
import sys, subprocess, json, hashlib
from pathlib import Path
if not __debug__:
    raise RuntimeError("Ohne -O starten")
if len(sys.argv)!=2:
    raise SystemExit("python3 -IBS kontrolllauf.py /pfad/zum/repo")
root = Path(sys.argv[1]).resolve() / "research/rax_cqg/dust_collapse"
a,b,c,d = [root/(v+("_v1_0" if v=="x6_scale_s2" else "_v0_1"))/"pruefung" for v in ("p3_anfangsreaktionen","p3_autonomie_6","p3_autonomie_7","x6_scale_s2")]
hashes = json.loads(Path(__file__).with_name("Dateistand.json").read_bytes())
for name,h in hashes.items():
    if hashlib.sha256((root/name).read_bytes()).hexdigest()!=h:
        raise ValueError(name)
def run(*args):
    subprocess.run([sys.executable,"-IBS",*args],check=True)
run(b/"kontrolle.py",a)
run(c/"zeugen_kontrolle.py",a,c/"Zeugen.json")
run(c/"grenzen.py",a)
sys.path.insert(0,str(d))
import verify as s2
model, data = a/"Modell.json", c/"Zeugen.json"
models, tab = json.loads(model.read_bytes())
rows = json.loads(data.read_bytes())
Q = s2.Q
y = s2.inverse.main(model,data)
for n in ("25","26"):
    for method in ("without_source_reactions","with_source_reactions"):
        assert Q(y[n][method]["center_residual_test_upper"]) < Q("1e-66")
structure = s2.versuch.checks(models,tab,rows)
prefix = s2.lokal.test(models)
proof = s2.fortsetzung.check(models,tab,rows)
for z in proof:
    assert Q(z["newton_upper"])<=Q("6.231e-31") and Q(z["q_upper"])<=Q("1.418e-11")
no = s2.exclusion(a,c)
result = dict(inversion=y,roles=prefix,controls=structure,finite_width=proof,sharp_exclusion=no,
              test=dict(d=str(s2.D0/2),delta_p=str(s2.EPS*s2.D0/2),sigma="1/2",weights=["3/4","1/4"]))
encoded = (json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False)+"\n").encode()
assert encoded == (d/"Ergebnisse.json").read_bytes()
print("PASS | S2 mit einzeln geprüften Eingabedateien, Ergebnisse.json bytegleich.")

