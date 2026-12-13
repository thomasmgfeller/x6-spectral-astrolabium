"""Fixed nearest-box decision and a sufficient all-errors certificate."""
from fractions import Fraction as Q
from functools import lru_cache
from vorlauf import EPS,decode_box


def distance(point,box):
    return max(max(Q(0),lo-point[k],point[k]-hi) for k,(lo,hi) in box.items())


def bounds(observation,template):
    assert observation.keys()==template.keys()
    lower=Q(0)
    upper=Q(0)
    for k,(lo,hi) in observation.items():
        a,b=template[k]
        lower=max(lower,lo-b-EPS,a-hi-EPS)
        upper=max(upper,a-lo+EPS,hi+EPS-b)
    return lower,upper


class LocalReading:
    def __init__(self,observation,templates):
        self.obs=observation
        self.templates=templates
        self.centre={k:(lo+hi)/2 for k,(lo,hi) in observation.items()}
        self.common={k:(hi-EPS,lo+EPS) for k,(lo,hi) in observation.items()}
        self.admissible_centre=all(a<=b for a,b in self.common.values())
        self.nominal=self.nearest(self.centre)
        self.intervals={j:bounds(observation,box) for j,box in templates.items()}

    def nearest(self,point):
        return min(self.templates,key=lambda j:(distance(point,self.templates[j]),j))

    def margin(self,cmd,wanted):
        good=[hi for j,(_,hi) in self.intervals.items() if cmd[j]==wanted]
        other=[lo for j,(lo,_) in self.intervals.items() if cmd[j]!=wanted]
        return min(other)-min(good) if other else None

    @lru_cache(maxsize=None)
    def shifted(self,rival):
        if not self.admissible_centre:
            return None
        trial={}
        for k,(lo,hi) in self.templates[rival].items():
            lower,upper=self.common[k]
            target=max(lo,min(hi,self.centre[k]))
            trial[k]=max(lower,min(upper,target))
        assert all(max(abs(x-self.obs[k][0]),abs(x-self.obs[k][1]))<=EPS for k,x in trial.items())
        return self.nearest(trial),trial


def predictions(bank,fit,local,source,prepare_witness,geometry_id,masses,validate):
    # Geometry is used only for scoring and equation checks. nearest() sees local measurements and fixed boxes.
    sites=bank['orte'];names=fit['referenzen']
    rows={i:LocalReading(local.features(source,i),{j:decode_box(bank['merkmale'][str(i)][j]) for j in names}) for i in sites}
    centre_allowed=all(r.admissible_centre for r in rows.values())
    out={}
    for t in masses:
        action=fit['befehle'][str(t)]
        def pair(n,i):
            return tuple(Q(action[str(n)][key].get(str(i),'0')) for key in ('vorbereitungsquelle','zusatzlast'))
        expected={i:pair(geometry_id,i) for i in sites}
        cmds={i:{j:pair(bank['referenz_grundordnung'][j],i) for j in names} for i in sites}
        actual={i:cmds[i][rows[i].nominal] for i in sites}
        wrong=[i for i in sites if actual[i]!=expected[i]]
        gaps={i:rows[i].margin(cmds[i],expected[i]) for i in sites}
        margins={i:x for i,x in gaps.items() if x is not None}
        uncertain=[i for i,m in margins.items() if m<=0]
        assert set(wrong)<=set(uncertain)
        physics=validate(t,actual)
        assert wrong or physics['beide']
        proof=None
        if prepare_witness and not physics['beide'] and centre_allowed:
            proof={'typ':'Mitten','feldgleichung':physics}
        if prepare_witness and physics['beide'] and uncertain and centre_allowed:
            for i in uncertain:
                for j in names:
                    if cmds[i][j]==actual[i]:
                        continue
                    chosen,obs=rows[i].shifted(j)
                    if cmds[i][chosen]==actual[i]:
                        continue
                    changed=dict(actual)
                    changed[i]=cmds[i][chosen]
                    equation=validate(t,changed)
                    if not equation['beide']:
                        proof=dict(typ='Einzelort',ort=i,richtung=j,ausgewaehlt=chosen,feldgleichung=equation)
                        break
                if proof:
                    break
        status='GARANTIERT' if not uncertain else 'GEGENBEISPIEL' if proof else 'OFFEN'
        assert not (status=='GARANTIERT' and not physics['beide'])
        out[str(t)]=dict(nominal=physics,abweichende_orte=wrong,ohne_abstandsgarantie=uncertain,
                         kleinste_distanzmarge=str(min(margins.values())) if margins else None,
                         referenzen_an_stellplaetzen={str(i):rows[i].nominal for i in sites},
                         fehlerstatus=status,zeuge=proof)
    return out


def scalar_test(data,t,cmd,solve):
    import sympy as sp
    n,full,L,rel,k11,k13,c=data
    future=sorted({1}|{j for i,j in rel if i==1})
    src=sp.Matrix([cmd.get(i,(0,0))[0] for i in range(n)])
    load=sp.Matrix([cmd.get(i,(0,0))[1] for i in range(n)])
    A=L+t*sp.eye(n)
    x=solve(A.extract(range(n),future),src)
    if x is None:
        return dict(beide=False,status='Vorbereitung_unvereinbar')
    phi=sp.zeros(n,1)
    for i,val in zip(future,x):phi[i]=val
    assert A*phi==src
    ok=[];out={}
    for branch,k in ((11,k11),(13,k13)):
        u=sum(a*b for a,b in zip(k,phi))/(sum(k)+t)
        rhs=(full[branch]+t*sp.eye(n+1))*sp.Matrix.vstack(phi,sp.Matrix([u]))
        assert rhs[n]==0
        matches=(rhs[:n,0]-src)==load
        out[str(branch)]=dict(empfang=str(u),last_passt=matches)
        ok.append(matches and u==1)
    return dict(beide=all(ok),status='Vorbereitung_moeglich',anschluesse=out)
