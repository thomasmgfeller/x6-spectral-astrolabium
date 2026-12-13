"""Offline-Prüfung der skalaren Verklebung und der Kräfte eines Geburtsereignisses."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1, sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
QUELLEN = ROOT / "quellen"
PAKETE = QUELLEN / "verklebung"
sys.dont_write_bytecode = True
sys.path.insert(0, str(PAKETE))
import sewing as sw


def lesen(p):
    return json.loads(p.read_bytes())


def verifizierte_eingaben():
    plan = lesen(ROOT / "Pruefplan.json")
    assert sha256((ROOT / "Pruefplan.json").read_bytes()).hexdigest() == (ROOT / "PLAN.sha256").read_text().split()[0]
    for name, ref in lesen(QUELLEN / "Verweise.json")["files"].items():
        data = (PAKETE / name).read_bytes()
        assert sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == ref["git_blob"]
    archiv = QUELLEN / "CST_DUST_Materiewirkung_Vorzeichen_Pruefpaket.zip"
    assert sha256(archiv.read_bytes()).hexdigest() == plan["vorlauf_sha256"]
    with ZipFile(archiv) as z:
        for line in z.read("SHA256SUMS").decode().splitlines():
            expected, name = line.split(maxsplit=1)
            assert sha256(z.read(name)).hexdigest() == expected
        return json.loads(z.read("Ergebnisse.json")), json.loads(z.read("Eichregister.json")), plan


def einschraenken(rel, vertices):
    return {(i,j) for i,j in rel if i in vertices and j in vertices}


def nahtpakete(A, S, B, rel):
    linke, rechte = (A | S), (S | B)
    left = sw.make_packet("left", linke, einschraenken(rel, linke), S, sorted(A)[:2])
    right = sw.make_packet("right", rechte, einschraenken(rel, rechte), S, sorted(B)[:2])
    return sw.sew_packets(left, right)


def direkte_matrix(v, rel):
    """Unabhängige ganzzahlige Hesse-Matrix in der Normierung A."""
    pos = {a:i for i,a in enumerate(v)}
    mat = [[0]*len(v) for _ in v]
    for a,b in rel:
        count = sum((a,m) in rel and (m,b) in rel for m in v)
        k = (1,-9,16,-8)[count] if count < 4 else 0
        i,j = pos[a],pos[b]
        mat[i][i] += k
        mat[j][j] += k
        mat[i][j] -= k
        mat[j][i] -= k
    return mat


def paararchiv():
    pairs = lesen(PAKETE / "history_pairs.json")
    codes = sorted({code for row in pairs for code in row["codes"]})
    assert len(codes) == 33 and len(pairs) == 1089
    assert {tuple(row["codes"]) for row in pairs} == set(product(codes,repeat=2))
    v = list(range(8))
    left, right, orders = {}, {}, {}
    for code in codes:
        rel = {(i,j) for i in range(5) for j in range(5) if code & (1 << (5*i+j))}
        shift = {(i+3,j+3) for i,j in rel}
        left[code] = sw.make_packet("left",range(5),rel,{3,4},[0,1])
        right[code] = sw.make_packet("right",range(3,8),shift,{3,4},[6,7])
        orders[code] = (rel,shift)
    counts = Counter()
    for row in pairs:
        a,b = row["codes"]
        joined = sw.sew_packets(left[a],right[b])
        rel = sw.transitive_closure(v, orders[a][0] | orders[b][1])
        assert joined["joint_action"] == sw.local_action(v,rel)
        h = sw.doubled_hessian(joined["joint_action"])
        assert [[-x for x in line] for line in h] == direkte_matrix(v,rel)
        assert joined["joint_action"]["F4"] == row["F4"] and joined["delta_F4"] == row["delta_F4"]
        nz = sum(x["coefficient"] != 0 for x in joined["cross_intervals"])
        assert nz == row["nonzero_cross_pairs"]
        counts[nz] += 1
    # Bind the scalar term in the published influence multiplier itself, including its sign.
    fields = lesen(PAKETE / "example_fields.json")
    ex = [lesen(PAKETE / name) for name in ("example_left.json","example_right.json")]
    sewn = sw.sew_packets(*ex)
    cross = sewn["cross_intervals"]
    tested = {}
    for i in v:
        slopes = []
        for direction in [1,-1]:
            vals = dict(fields, q=dict(fields["q"]))
            vals["q"][str(i)] = str(Q(vals["q"][str(i)]) + direction*Q(1,19))
            slopes.append(-2*Q(sw.influence_components(sewn,vals)["scalar_over_beta"]))
        analytic = Q(0)
        for edge in cross:
            a,b,k = (edge[x] for x in ("source","target","coefficient"))
            analytic += (int(i==a)-int(i==b))*k*(Q(fields["q"][str(a)])-Q(fields["q"][str(b)]))
        assert (slopes[0]-slopes[1])/(2*Q(1,19)) == analytic
        tested[str(i)] = str(analytic)
    assert any(Q(x) for x in tested.values())
    return dict(paare=len(pairs), mit_kreuzkraft=len(pairs)-counts[0],
                nichtnull_kreuzpaare_histogramm=dict(sorted(counts.items())), beispiel_gradient=tested)


def schnitte(v, rel, sender, empfaenger):
    """Every cross cover must touch the seam, so whole residual components go on one side."""
    covers = {(a,b) for a,b in rel if not any((a,z) in rel and (z,b) in rel for z in v)}
    adj = {a:set() for a in v}
    for a,b in covers:
        adj[a].add(b)
        adj[b].add(a)
    volles_modell = sw.local_action(v,rel)
    count = typ = 0
    eligible = []
    for s1,s2 in combinations(sorted(v),2):
        if (s1,s2) in rel or (s2,s1) in rel:
            continue
        S = {s1,s2}
        todo = v - S
        A, B, neutral = set(), set(), []
        while todo:
            pending = [next(iter(todo))]
            comp = {pending[0]}
            while pending:
                extra = (adj[pending.pop()] & todo) - comp
                pending.extend(extra)
                comp.update(extra)
            todo -= comp
            before = any((x,s) in rel for x in comp for s in S)
            after = any((s,x) in rel for x in comp for s in S)
            if before and after:
                break
            if before:
                A |= comp
            elif after:
                B |= comp
            else:
                neutral.append(comp)
        else:
            for flags in product([False,True], repeat=len(neutral)):
                l, r = A.copy(), B.copy()
                for part,flag in zip(neutral,flags):
                    (r if flag else l).update(part)
                if min(len(l),len(r)) < 2:
                    continue
                count += 1
                assert nahtpakete(l,S,r,rel)["joint_action"] == volles_modell
                if empfaenger <= r and not (sender & r):
                    typ += 1
                    eligible.append(dict(naht=sorted(S),links=sorted(l),rechts=sorted(r)))
    return dict(saemtliche=count,mit_quellen_links_oder_auf_der_naht_und_empfaengern_rechts=typ,
                passende_schnitte=eligible)


def einzel(order, parameter):
    rel = set(map(tuple,order["ordnung"]))
    assert sha256(json.dumps(sorted(rel), separators=(",",":")).encode()).hexdigest() == order["id"]
    n,x = order["N"],order["zusatz"]
    v=set(range(n))
    r=n-1
    c=r-1
    old=list(range(r))
    assert not any(i==r for i,j in rel)
    full = direkte_matrix(sorted(v),rel)
    lold = direkte_matrix(old,einschraenken(rel,set(old)))
    k = [-full[i][r] for i in old]
    s = sum(k)
    for i in old:
        for j in old:
            assert full[i][j]-lold[i][j] == (k[i] if i==j else 0)
        # The new future column is exactly absent from the old birth rows.
        assert full[i][r] == -k[i] and full[r][i] == -k[i]
    # A directed old birth equation contains no future field, while the new
    # birth equation uses the complete predecessor row of the terminal block.
    directed_c_r = 0
    directed_r_c = -k[c]
    assert (full[c][r]-directed_c_r, full[r][c]-directed_r_c) == (-1,0)
    assert k[c] == k[x] == 1 and k[21] == -9 and s == {11:7,13:32}[x]
    pastc = {a for a,b in rel if b==c}
    assert x not in pastc and not any(i==c and j in old for i,j in rel)
    assert sum(-lold[c][a] for a in pastc)==20
    for profile in ["archivkragen","minimaler_rand"]:
        assert {11,13,21,c,r} <= set(order["profildaten"][profile]["freie_orte"])
    past = {a for a,b in rel if b==r}
    seam={c,x}
    assert {i for i in past if not any((i,j) in rel for j in past)} == seam
    # Both old endpoints are maximal in the selected terminal's past. A second,
    # incomparable terminal supplies the second outer vertex required by the serializer.
    clone = n
    vv = past | {r,clone}
    clone_rel = einschraenken(rel, vv) | {(i,clone) for i in past}
    joint = nahtpakete(past-seam,seam,{r,clone},clone_rel)
    assert joint["joint_action"] == sw.local_action(vv,clone_rel)
    trials = {}
    for t in parameter:
        den = s+t
        assert den > 0
        phi = [Q((i*i+3*i+1)%19-9,31) for i in old]
        source = Q(7,23)
        def terminal(values):
            return (source + sum(a*b for a,b in zip(k,values)))/den
        def effective(values):
            return (sum(a*b*b for a,b in zip(k,values))-den*terminal(values)**2)/2
        u = terminal(phi)
        grad = [a*(b-u) for a,b in zip(k,phi)]
        joint_val = (sum(a*(u-b)**2 for a,b in zip(k,phi))+t*u*u)/2-source*u
        assert joint_val == effective(phi)
        step = Q(1,37)
        for i in old:
            plus,minus = phi.copy(),phi.copy()
            plus[i] += step
            minus[i] -= step
            assert (effective(plus)-effective(minus))/(2*step) == grad[i]
            assert sum((full[i][j]-lold[i][j])*phi[j] for j in old) + full[i][r]*u == grad[i]
        ref = Q(1)/(20+t)
        recv = ref/den
        # Compare with the actual stationary two-site block, also for a source on the future vertex.
        A,C,B = full[c][c]+t, full[c][r], full[r][r]+t
        assert A == t+21 and C == -1 and B == den
        det = A*B-C*C
        stationary = [[B/det,-C/det],[-C/det,A/det]]
        for j in range(2):
            assert A*stationary[0][j] + C*stationary[1][j] == int(j==0)
            assert C*stationary[0][j] + B*stationary[1][j] == int(j==1)
        forward = stationary[1][0]
        diff_rel = (recv-forward)/forward
        assert forward == stationary[0][1] == 1/det > 0
        assert 0 < diff_rel == (den-1)/((t+20)*den) < Q(1,20)
        trials[str(t)] = dict(phi_c=str(ref), phi_r=str(recv), last_c=str(ref-recv),
            zweier_stationaer_vorwaerts_und_rueckwaerts=str(forward),zweier_gerichtet_rueckwaerts="0",
            zweier_relative_mehrantwort_gerichtet=str(diff_rel))
    return k, dict(N=n,anschluss=x,gewichtssumme=s,aktive_altorte=[i for i in old if k[i]],
        zweipunktnaehte=schnitte(v,rel,{21,c},{r}),synthetische_kontrolle=True,proben=trials)


def doppel(gemeinsam, singles, parameter):
    rel = set(map(tuple,gemeinsam["ordnung"]))
    (k1,d1,o1),(k2,d2,o2) = singles
    r = len(k1)
    c = r-1
    old = list(range(r))
    v = set(range(r+2))
    assert k1[11] == k2[13] == 1 and k1[13] == k2[11] == 0
    assert {(a,b) for a,b in rel if b<r} == {(a,b) for a,b in o1 if b<r} == {(a,b) for a,b in o2 if b<r}
    assert rel == o1 | {(a,r+1) for a,b in o2 if b==r}
    matrix = direkte_matrix(sorted(v),rel)
    alt = direkte_matrix(old,einschraenken(rel,set(old)))
    assert matrix[r][r+1] == 0
    assert [[-matrix[i][j] for i in old] for j in [r,r+1]] == [k1,k2]
    assert matrix[r][r] == 7 and matrix[r+1][r+1] == 32
    for i in old:
        for j in old:
            assert matrix[i][j]-alt[i][j] == (k1[i]+k2[i] if i==j else 0)
    support = {i for i in old if k1[i] or k2[i]}
    cases = {}
    for t in parameter:
        # Linear and affine coefficients of the eliminated real action. The full two-terminal
        # Schur complement is assembled independently from the joined global Laplacian.
        den1,den2 = t+7,t+32
        masses = [den1,den2]
        rhs = [Q(3,19),-Q(4,23)]
        for i in old:
            for j in old:
                p = (k1[i] if i==j else 0)-k1[i]*k1[j]/den1
                q = (k2[i] if i==j else 0)-k2[i]*k2[j]/den2
                q_alt = (k2[j] if j==i else 0)-k2[j]*k2[i]/den2
                p_alt = (k1[j] if j==i else 0)-k1[j]*k1[i]/den1
                schur = matrix[i][j]-alt[i][j]-sum(matrix[i][z]*matrix[z][j]/masses[z-r] for z in [r,r+1])
                assert p==p_alt and q==q_alt and p+q == q+p == schur
            assert -k1[i]*rhs[0]/den1-k2[i]*rhs[1]/den2 == sum(matrix[i][z]*rhs[z-r]/masses[z-r] for z in [r,r+1])
        # Opposed receiver fields at zero old data and terminal source response rank.
        u = Q(1,32768)
        inputs = [den1*u,-den2*u]
        recv = [a/b for a,b in zip(inputs,masses)]
        last = [sum(matrix[i][z]*recv[z-r] for z in [r,r+1]) for i in old]
        assert last[c] == last[21] == 0 and last[11] == -u and last[13] == u
        response = [[matrix[i][z]/masses[z-r] for z in [r,r+1]] for i in [11,13]]
        det = response[0][0]*response[1][1] - response[0][1]*response[1][0]
        assert det == 1/(den1*den2)
        diff = Q(d2["proben"][str(t)]["last_c"])-Q(d1["proben"][str(t)]["last_c"])
        assert diff == 25/((t+20)*den1*den2)
        # Joint load-free basis: every old field on the union of supports must equal
        # both receiver values (shared c). Uniform support is allowed iff t=0, J=0.
        basis = [[Q(i==j) for i in old] for j in sorted(set(old)-support)]
        if not t:
            basis.append([Q(i in support) for i in old])
        for b in basis:
            for k,den in [(k1,den1),(k2,den2)]:
                terminal = sum(a*q for a,q in zip(k,b))/den
                assert all(a*(q-terminal)==0 for a,q in zip(k,b))
        cases[str(t)]=dict(lastdifferenz_an_c=str(diff),antwortdeterminante=str(det),rang=2,
            endquellen=list(map(str,inputs)),last_an_21_c_11_13=[str(last[i]) for i in [21,c,11,13]],
            dimension_gemeinsamer_lastfreier_altprofile=len(basis),impulsschub_kommutiert=True)
    return dict(N=r+2,anzahl_alte_orte=r,aktive_vereinigung=sorted(support),
                zweipunktnaehte=schnitte(v,rel,{21,c},{r,r+1}),proben=cases)


def berechnen():
    singles, doubles, plan = verifizierte_eingaben()
    assert sha256((ROOT/"Impulsplan.json").read_bytes()).hexdigest()==(ROOT/"IMPULSPLAN.sha256").read_text().split()[0]
    assert sha256((ROOT/"Zweierplan.json").read_bytes()).hexdigest()==(ROOT/"ZWEIERPLAN.sha256").read_text().split()[0]
    archive = paararchiv()
    parameter = list(map(Q,plan["massenparameter"]))
    rows = singles["ordnungen"]
    assert len(rows)==6 and len(singles["pruefungen"])==20
    assert len({item["name"] for item in singles["pruefungen"]})==10
    assert {o["id"] for o in rows} == {p["ordnungs_id"] for p in singles["pruefungen"]}
    by_order = {}
    for o in rows:
        k,record = einzel(o,parameter)
        by_order[o["N"],o["zusatz"]] = (k,record,set(map(tuple,o["ordnung"])))
    out = {}
    for name,joined in sorted(doubles.items()):
        n = int(name[1:])
        out[name]=doppel(joined,[by_order[n-1,x] for x in [11,13]],parameter)
    assert len(out)==3
    return dict(archivkontrolle=archive,einzel=[z[1] for _,z in sorted(by_order.items())],
                doppel=out,praeparationen=10,anordnungen=20,P3="HOLD",piloten="0/8 ausgeführt",
                kontrollpunkte="0/60 ausgeführt")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Die Prüfung benötigt aktives assert; Python ohne -O verwenden.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vergleichen",action="store_true",help="Register neu berechnen und auf Gleichheit prüfen")
    parser.add_argument("--ausgabe",type=Path,help="neu berechnetes JSON schreiben")
    args=parser.parse_args()
    result=berechnen()
    if args.vergleichen:
        assert json.loads(json.dumps(result)) == lesen(ROOT/"Kraftregister.json")
    if args.ausgabe:
        args.ausgabe.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print("PASS – 1089 Wirkungsvergleiche, sechs Einzel- und drei Doppelordnungen, sieben exakte Parametertests je Ordnung.")
