"""Nachträgliche Kontrolle der Einzelweltfehler aus dem analytischen Poissonmodell."""
from fractions import Fraction
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import binom, binomtest, poisson

from auswerten import kodieren


def kontrolle(data):
    out={}
    for name,s in data['Stufen'].items():
        mu = int(name)
        tau = Fraction(s['Schwelle'])
        nmax = int(poisson.isf(1e-14,mu))
        n = np.arange(nmax+1)
        p_n = poisson.pmf(n,mu)
        rest = float(poisson.sf(nmax,mu))
        assert rest < 1.1e-14
        grenze = np.array([int(tau*int(i)) for i in n])
        check = {}
        for i,r in enumerate((1024,2048)):
            f = float((Fraction(r)-Fraction(1,3))/4096)
            # K bei gegebenem N ist binomial. Gleichheit stimmt für klein.
            prob = binom.cdf(grenze,n,f) if i else binom.sf(grenze,n,f)
            fehler = float(p_n @ prob)
            obs = s['Einzelwelt'][str(r)]['fehler']
            check[str(r)] = dict(Analytische_Fehlerquote=round(fehler,10),
                               Beobachtete_Fehlerquote=obs['Quote'],
                               Deskriptiver_Binomial_p_Wert=round(float(binomtest(
                                   obs['Anzahl'],obs['Nenner'],fehler).pvalue),7))
        out[name] = dict(Einzelwelt=check,Abbruch_n=nmax,Poisson_Restmasse=rest)
    return out


if __name__ == '__main__':
    result = json.loads(Path(sys.argv[1]).read_bytes())
    sys.stdout.buffer.write(kodieren(kontrolle(result)))
