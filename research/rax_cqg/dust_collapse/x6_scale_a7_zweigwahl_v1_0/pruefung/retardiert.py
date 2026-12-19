# SPDX-License-Identifier: Apache-2.0
"""S2-Auslese ohne Rückschreiben und Vergleich mit einer Hilfsiteration.

Der Schnitt verändert nur die angegebenen Quellzeilen. Er liefert keine
neue Wirkung. Die eingefrorenen B und G der Hilfsiteration stammen aus den
A7-Lösungen und sind bei der Entstehung der Quellen nicht bekannt.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json

K, E, R = 2**22, Q("1e-11"), Q("1e-58")
H = E * Q("0.001901") / K


def _clip(u):
    return min(Q(1), max(Q(-1), u))


def _folge(g, ua, ub, alpha=Q(1), gamma=Q(1), d=1):
    """u[n+1]=(1−α)u[n]+αγg clip(u[n−d]), Start mit u[-1],u[0]."""
    assert 0 < alpha <= 1 and 0 <= gamma <= 1 and d in (0, 1)
    u = [ua, ub]
    for _ in range(6):
        u.append((1-alpha)*u[-1] + alpha*gamma*g*_clip(u[-1-d]))
    return u[2:]


def run():
    if not __debug__:
        raise RuntimeError("Prüfung ohne -O oder -OO ausführen.")
    data = (Path(__file__).resolve().parent / "basis" / "Zentren_neu.json").read_bytes()
    assert sha256(data).hexdigest() == "928e00471b51c38eb6644fe4f589e4fcda4a1a069703512084767b12fcd7ea84"
    cases = json.loads(data)
    assert len(cases) == 31
    gruppen, aussen, neutral, einzel = {}, 0, 0, 0
    for name, vec in cases.items():
        n, end, modus, s = name.split("_")
        n, s = int(n), int(s)
        v = list(map(Q, vec))
        t, w, pi = v[:n], v[n:2*n], v[2*n:]
        if name == "26_8.45_4_+1":
            assert w[6]+R < 0
            continue
        assert n in (25, 26) and len(pi) == 4 and w[17] == w[20] == w[22] == 0
        x, p = t[20]-t[17], pi[2]-pi[1]
        D = t[18]-(t[17]+t[20])/2
        # Gemeinsame Zeile ohne den Leser. Die eingehenden Zielgewichte sind null.
        c = {7:16, 8:-8, 21:-9, 22:1, 23:16, 24:(-8 if n == 25 else 16)}
        L0 = sum(a*w[j] for j, a in c.items())
        B = K + L0 + (1-E/2)*w[18]
        G = E*w[18]*D
        assert sum(map(abs, c.values())) + 1 <= 67
        bl, bh = B-67*R, B+67*R
        gl, gh = E*(w[18]-R)*(D-2*R), E*(w[18]+R)*(D+2*R)
        assert bl > K-17 and D > 2*R and w[18] > R
        lo, hi = gl/(bh*H), gh/(bl*H)
        assert Q("1.04683") < lo <= hi < Q("1.06079")
        assert Q("0.94270") < 1/hi <= 1/lo < Q("0.95526")
        assert Q(19, 20)*hi < 1 or Q(19, 20)*lo > 1
        gruppen.setdefault((n, end, modus), {})[s] = Q(19, 20)*lo > 1

        # Schnitt A entfernt nur Gs. S2 liest weiterhin mit s=clip(x/h).
        assert abs(p-K*x) < Q("1e-65")
        assert abs(G*s-(B-K)*x-p) < Q("1e-65")
        if s:
            assert s*x-2*R > H and s*p-2*R > Q("1.99e-14")
            assert Q("1.99e-14") < bl*(abs(x)-2*R) <= bh*(abs(x)+2*R) < Q("2.017e-14")
            rest = abs((B-K)*x+p)
            err = R*(2 + 2*abs(B-K) + 67*(abs(x)+2*R))
            assert Q("1.99e-14") < rest-err <= rest+err < Q("2.017e-14")
            aussen += 1
        else:
            assert x == p == 0
            neutral += 1

        # Schnitt B entfernt die gesamte Reaktion des Lesers an den Quellen.
        # Direkte Summation der übrigen Terme samt Fehler in der ganzen Box.
        for i, impulse in ((17, pi[1]), (20, pi[2])):
            rest = sum(a*w[j]*(t[j]-t[i]) for j, a in c.items()) - impulse
            err = R*(1 + sum(abs(a)*(abs(t[j]-t[i])+2*(abs(w[j])+R))
                              for j, a in c.items()))
            assert -Q("0.002017") < rest-err <= rest+err < -Q("0.00199")
            einzel += 1

        # Hilfsiteration an den rationalen Zentren. Die strikte Ungleichung
        # g>1 sichert die Sättigungsfälle in den ganzen Boxen.
        g = G/(B*H)
        assert _folge(g, 0, 0) == [0]*6
        assert _folge(g, -1, 1, gamma=0) == [0]*6
        assert _folge(g, -1, 1, d=0) == [g]*6
        assert _folge(g, -1, 1) == [-g, g]*3

    assert len(gruppen) == 10 and (aussen, neutral, einzel) == (20, 10, 60)
    assert all(set(d) == {-1, 0, 1} and len(set(d.values())) == 1 for d in gruppen.values())
    stark = sorted({f"N{n}, T={t}" for (n, t, _), d in gruppen.items() if d[0]})
    assert sum(d[0] for d in gruppen.values()) == 6
    return dict(Boxen=30, Randaufgaben=10, Neutrale=neutral, Aeussere=aussen,
                g_offen=["1.04683", "1.06079"], gamma_krit_offen=["0.94270", "0.95526"],
                gamma_095_ueberkritisch=stark, gamma_095_Aufgaben_ueberkritisch=6,
                Schnitt_A_Betrag_Differenz_aussen_offen=["1.99e-14", "2.017e-14"],
                Schnitt_B_Einzelzeilen=einzel, Schnitt_B_Rest_offen=["-0.002017", "-0.00199"],
                Hilfsiteration="alpha=gamma=1, d=1, Start (-1,+1), Folge (-g,+g) periodisch")


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
