"""Optionaler Zertifikatfinder; die Freigabe jedes Zeugen erfolgt rein rational in gewicht.py."""
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import numpy as np
import sympy as sp
from scipy.optimize import linprog
from gewicht import matrix,pruefe

ROOT=Path(__file__).resolve().parent
if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        v=Path(tmp)
        with ZipFile(ROOT/'quellen/Vier_Marken.zip') as z:z.extractall(v)
        keys,cols,rhs=matrix(v)
        m=np.array([[c.get(i,0) for c in cols] for i in range(82)])
        cert={}
        for a in (0,1):
            b=rhs(F(a))
            res=linprog(np.zeros(len(keys)),A_eq=m,b_eq=[float(x) for x in b],bounds=(0,None),method='highs-ds',
                        options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
            if not res.success:raise RuntimeError(res.message)
            active=np.flatnonzero(res.x>1e-11)
            mat=sp.Matrix(m[:,active].tolist()); names=mat.T.rref()[1]
            assert len(names)==len(active)
            exact=mat[list(names),:].inv()*sp.Matrix([sp.Rational(b[i].numerator,b[i].denominator) for i in names])
            weights={','.join(map(str,keys[j])):str(w) for j,w in zip(active,exact,strict=True) if w}
            cert[str(a)]=weights
        print(pruefe(v,cert))
        (ROOT/'Randzeugen.json').write_text(json.dumps(cert,sort_keys=True,indent=2)+'\n')
