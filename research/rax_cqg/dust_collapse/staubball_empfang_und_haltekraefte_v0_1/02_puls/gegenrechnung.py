"""Point trajectories, independent of the interval solver and its reduced equations."""
import numpy as np
from scipy.integrate import solve_ivp

def energie(y, ein, m):
    u,b,c,q,v,w,h,p=y
    B=(c-b)**2-(c-u)**2
    return (m*(v*v+w*w+h*h)+p*p+q*q+ein*(q-B)**2)/2

def rechnen(u,delta,m,aktiv,ende):
    y=np.array([u,u+delta,1.,0.,0.,0.,0.,0.])
    ausgabe=[]
    fehler=0.
    for von,bis,ein in [(0.,1.,int(aktiv)),(1.,ende,0)]:
        def gleichung(s,y):
            u,b,c,q,v,w,h,p=y
            rb,ru=c-b,c-u
            B=rb*rb-ru*ru
            k=ein*(q-B)
            return [v,w,h,p,k*2*ru/m,-k*2*rb/m,k*2*(rb-ru)/m,-q-k]
        sol=solve_ivp(gleichung,(von,bis),y,method="DOP853",atol=1.e-15,rtol=1.e-12,max_step=1/16)
        assert sol.success
        anfang=energie(y,ein,m)
        for yy in sol.y.T:
            fehler=max(fehler,abs(energie(yy,ein,m)-anfang))
            assert abs(sum(yy[4:7]))<1.e-12
        y=sol.y[:,-1]
        ausgabe.append(y.copy())
    assert fehler<1.e-16
    return ausgabe,fehler
