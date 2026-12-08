"""Exact feasibility for local preparation sources and additional stationary loads."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def sparse(vector):
    return {str(i): str(v) for i,v in enumerate(vector) if v}


class LocalControl:
    def __init__(self, geos, solver, keys, masks, mass):
        self.geos = geos
        self.keys = list(keys)
        self.mass = mass
        self.solver = solver
        self.masks = masks
        self.offset = {}
        blocks, values, self.names = [], [], []
        offset = 0
        for key in self.keys:
            data = geos[key][0]
            mat, rhs, names, allowed = solver.conditions(data, masks[key], mass)
            assert allowed == set(masks[key])
            self.offset[key] = offset
            offset += mat.cols
            blocks.append(mat)
            values.append(rhs)
            self.names.extend(f'{key}/{name}' for name in names)
        self.base = sp.diag(*blocks)
        self.values = sp.Matrix.vstack(*values)
        self.n = self.base.cols
        self.lookup = {}
        for key in self.keys:
            n, _, L, _, a, _, _ = geos[key][0]
            for i in masks[key]:
                start = self.offset[key]
                s = sp.zeros(1,self.n)
                s[:,start:start+n] = L.row(i) + mass*sp.eye(n).row(i)
                h = sp.zeros(1,self.n)
                h[start+i] = a[i]
                self.lookup[key,i] = (s,h,a[i])

    def run(self, roles, loads=None):
        names = list(self.names)
        rows, right = [], []
        representatives = ({},{})
        if loads is None: loads=roles
        for (key,i),(s,h,w) in self.lookup.items():
            for channel,rule in enumerate((roles,loads)):
                role=rule[key,i]
                if role in representatives[channel]:
                    j,k=representatives[channel][role]
                    s0,h0,w0=self.lookup[j,k]
                    row,value,kind=(s-s0,0,'Quelle') if channel==0 else (h-h0,w-w0,'Last')
                    rows.append(row);right.append(value)
                    names.append(f'{kind}/{key}.{i}={j}.{k}')
                else:
                    representatives[channel][role]=(key,i)
        A = sp.Matrix.vstack(self.base,*rows) if rows else self.base
        b = self.values.col_join(sp.Matrix(right)) if right else self.values
        x = self.solver.solve(A,b)
        if x is None:
            y = self.solver.solve(A.row_join(b).T,sp.Matrix([0]*A.cols+[1]))
            assert (y.T*A).is_zero_matrix and (y.T*b)[0]==1
            return dict(moeglich=False,zeugnis={name:str(v) for name,v in zip(names,y,strict=True) if v})
        fields,commands,rule = {},{},{'quelle':{},'last':{}}
        for key in self.keys:
            n,full,L,rel,a,bw,c = self.geos[key][0]
            start = self.offset[key]
            phi = x[start:start+n,0]
            src = (L+self.mass*sp.eye(n))*phi
            forces = []
            for branch in (11,13):
                field=sp.Matrix.vstack(phi,sp.ones(1,1))
                rhs=(full[branch]+self.mass*sp.eye(n+1))*field
                assert rhs[n]==0
                load=rhs[:n,0]-src
                assert all(src[i]==load[i]==0 for i in set(range(n))-set(self.masks[key]))
                forces.append(load)
            assert forces[0]==forces[1]
            fields[str(key)]=sparse(phi)
            commands[str(key)]={'quelle':sparse(src),'last':sparse(forces[0])}
            for i in self.masks[key]:
                for tag,by_site,val in [('quelle',roles,src[i]),('last',loads,forces[0][i])]:
                    name=by_site[key,i]
                    assert name not in rule[tag] or rule[tag][name]==str(val)
                    rule[tag][name]=str(val)
        return dict(moeglich=True,felder=fields,befehle=commands,regel=rule)
