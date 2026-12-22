# SPDX-License-Identifier: Apache-2.0
"""Rationale Ober- und Untergrenze für die Anzahl diskreter Reglerwerte."""
from regler import STUFEN,GRENZE,quelle,empfang,regle
def stufe(mode,s,T,r,idx,dx,W,U):
    from nachweis import tangente,diff,betrag,sub,sym,lo,hi,Q,DW,GRENZEN
    col=tangente(T,r,-3,DW,dx)
    def schranke(j,l,h):
        p=diff(T[j],-3)/DW
        e=Q()
        for b,(a,z) in zip(dx[j],col,strict=True):
            p+=b*((a+z)/2)
            e+=betrag(b,r)*(z-a)/2
        p=sub(p,{-1:(l+h+(h-l)*sym(-1))/2})
        return (lo(p,r)-e)*10**6,(hi(p,r)+e)*10**6
    # skaliert mit 10^9 für a, x, y. W-Abstände in 10^-3.
    cnt=4 if mode!='U' else 1
    tab=STUFEN[mode+str(s)]
    assert len(tab)==cnt and GRENZE==(0,166,440,626,750)
    assert W[2][0]>-Q('1.3e-10') and W[2][1]<Q('1.3e-10')
    assert U[2][1]<-Q('.10199') and U[0][0]>Q('12.969')
    # Untergrenze. Vereinigungsbreite von höchstens 2m Intervallen pro Ausgang.
    c=Q('.0248')
    L=Q(0)
    for _ in range(3):
        L+=(2*(c*Q('2.2')+Q('.053'))+Q('.13')*2*DW-Q('.10199')*L)/(c*Q('12.969'))
    assert 2*L<Q('2.92')<3
    bounds=[Q(),Q()]
    for i,level in enumerate(tab):
        assert 0<level[0]<level[1]<level[2]<27000
        assert Q('.0037827875')+Q(level[2],10**7)<DW
        l,h=[Q(2*j,cnt)-1 for j in (i,i+1)]
        controls=[schranke(j,l,h) for j in idx]
        for j,(g0,g1) in enumerate(zip(GRENZE,GRENZE[1:])):
            k=Q(level[j-1],10**4) if j else Q()
            for row,((a,b),(f,g),tol) in enumerate(zip(U[:2],controls,(Q('2.2'),Q('.053')),strict=True)):
                assert a>0 and f>0
                u=a*g0/1000-g*k
                v=b*g1/1000-f*k
                err=max(-u,v)
                assert err<tol,(mode,s,i,j,row,float(err))
                bounds[row]=max(bounds[row],err)
            L0,H0=GRENZEN[mode]
            D=L0+(H0-L0)*Q(2*i+1,2*cnt)
            for bit in (-1,1):
                for sign in (-1,1):
                    value=empfang(bit)+sign*Q(g0+g1,2*10**12)
                    assert quelle(value)==(bit,sign*j)
                    assert regle(mode,D,s,0,sign*j)==2049-sign*k/1000
    assert bounds[0]<Q('2.192') and bounds[1]<Q('.052957')
    print('PASS 7 Stufen, 1 Bit. Obere Fehler *1e9',*(float(v) for v in bounds))
