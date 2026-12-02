"""Vorwärtsmodell. Koordinaten und Radius werden nie an die Auslesesoftware übergeben."""
import io
import json
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.spatial import cKDTree

from leser import Ordnung

ROOT = Path(__file__).resolve().parent
RADII = (1024, 2048)
QUELLE = 'f8e72502f95e4fc114fba28f42931550a39bb4574acecbb22c67593d2b75b929'


def archiv():
    data = (ROOT/'quellen/PR423.zip').read_bytes()
    assert sha256(data).hexdigest() == QUELLE
    with ZipFile(io.BytesIO(data)) as a:
        for line in a.read('SHA256SUMS').decode().splitlines():
            digest, path = line.split('  ', 1)
            assert sha256(a.read(path)).hexdigest() == digest
        punkte = json.loads(a.read('eingaben/Ortszeugen.json'))['heavy']['gleiches_Seitenbit']
        befunde = json.loads(a.read('Ergebnisse.json'))
        bits = befunde['Praeparationen']['heavy']['gleiches_Seitenbit']['17']['Kugeltest']['Ereignisbits_konstant']
        with ZipFile(io.BytesIO(a.read('eingaben/PR422_Pruefpaket.zip'))) as b:
            vor = json.loads(b.read('Ergebnisse.json'))
            ref = json.loads(b.read('eingaben/Vergleichspaar.json'))['relation']
    uhren = vor['Randpraeparationen']['heavy']['Zwei_Links_Parameterrechteck']['normierte_Uhren']
    zeiten = [sum(map(Fraction, box))/2 for box in uhren]
    punkte = [list(map(Fraction, p)) for p in punkte]
    faktor = (zeiten[22]-zeiten[17]) / (zeiten[21]-zeiten[17])
    punkte.append([x+faktor*(y-x) for x, y in zip(punkte[17], punkte[21])])
    a = np.array([[float(t), *map(float,p)] for t,p in zip(zeiten,punkte)])
    relation = tuple(sorted([tuple(p) for p in ref] + [(i,22) for i in vor['Vergangenheit_22']]
                            + [(22,j) for j in vor['Zukunft_22']]))
    assert len(relation) == 161 and relation == direktordnung(a)
    for radius in RADII:
        assert tuple((~innen_direkt(a,radius)).astype(int)) == tuple(bits)
    assert all(befunde[key]['Status'] == 'NOT_RUN' for key in ('physische_Pilotradien','physische_P3_Punkte'))
    return a, tuple(bits), relation


def direktordnung(punkte):
    """Kontrollweg über sämtliche Paare, einschliesslich der alten Ereignisse."""
    i,j = np.triu_indices(len(punkte),1)
    v = punkte[j] - punkte[i]
    ok = v[:,0]**2 > np.sum(v[:,1:]**2,axis=1)
    return tuple(sorted((int(a),int(b)) if dt>0 else (int(b),int(a))
                        for a,b,dt in zip(i[ok],j[ok],v[ok,0])))


def innen_direkt(punkte, radius):
    t,x,y,z = punkte.T
    c = (t-.5)/8
    return x*x + y*y + (z+radius)**2 < (radius-c)**2


def streuen(rng, mu):
    n = rng.poisson(mu)
    u = rng.random((n,4))
    t = (15+2*u[:,0])/32
    q = 4096*u[:,1]
    phi = 2*np.pi*u[:,2]
    w = u[:,3]
    c = (t-.5)/8
    punkte = np.column_stack((t,np.sqrt(q)*np.cos(phi),np.sqrt(q)*np.sin(phi),-w-c))
    seiten = []
    for r in RADII:
        bit = q < 2*(r-c)*w-w*w
        assert np.array_equal(bit, innen_direkt(punkte,r))
        seiten.append(bit)
    assert not np.any(seiten[0] & ~seiten[1])
    assert np.all(np.sum(punkte[:,1:]**2,axis=1) < (66-t)**2)
    return punkte, seiten


def erweitern(alt, punkte):
    basis, bits, alte_relation = alt
    neue = []
    paarliste = cKDTree(punkte[:,1:]).query_pairs(1/16, output_type='ndarray')
    for i,j in paarliste:
        v = punkte[j]-punkte[i]
        if v[0]**2 > v[1:]@v[1:]:
            neue.append((23+int(i),23+int(j)) if v[0]>0 else (23+int(j),23+int(i)))
    # Ein alter Punkt ist nur erreichbar, wenn bereits sein Querabstand klein genug ist.
    dtmax = max(abs(17/32-basis[:,0]).max(),abs(15/32-basis[:,0]).max())
    quergrenze = np.hypot(basis[:,1],basis[:,2]).max()+dtmax+1e-9
    for i in np.flatnonzero(np.hypot(punkte[:,1],punkte[:,2]) <= quergrenze):
        v = punkte[i] - basis
        for j in np.flatnonzero(v[:,0]**2 > np.sum(v[:,1:]**2,axis=1)):
            neue.append((int(j),23+int(i)) if v[j,0]>0 else (23+int(i),int(j)))
    return Ordnung(bits,tuple(range(23,23+len(punkte))),tuple(sorted((*alte_relation,*neue))))
