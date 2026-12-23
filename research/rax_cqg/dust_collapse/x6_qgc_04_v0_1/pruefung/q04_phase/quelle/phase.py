"""X6-QGC-02. Deterministische Entwurfsprüfung, ohne Messdaten oder Gerätezugriff."""
import cmath
import csv
from dataclasses import dataclass, replace
from math import asin, atan2, cos, degrees, hypot, isfinite, log, pi, radians, sin, sqrt, tau
from pathlib import Path
import sys

# Beispiele und Anforderungsgrenzen. Sämtliche Winkel intern in rad.
BLOCKS, MEASUREMENTS, N, ALPHA = 1500, 6, 100_000_000, 0.001
EPS = sqrt(2 * log(4 * BLOCKS * MEASUREMENTS / ALPHA) / N)
RMIN = .90
STAT = asin(sqrt(2) * EPS / RMIN)
EDGE, INST, ZERO, TRANSFER = .004, .0015, .002, .003
SPEED = .1                     # rad/s, als externe Annahme
TIME = .100 / 2 + .001 / 2 + .0001
LIMIT = 2 * asin(.01)
STEP = radians(.01)
PROFILE = (0,45,90,135,180,0,45,90,135,180,90,90,270,90,270)
MIX = {5,6,7,8,9,11}

class Stop(ValueError):
    pass

def need(ok, why):
    if not ok:
        raise Stop(why)

def wrap(x):
    return atan2(sin(x), cos(x))

def worst(speed):
    return EDGE + STAT + INST + ZERO + TRANSFER + speed * TIME

@dataclass(frozen=True)
class Pilot:
    # Ideale fotoelektrische Zähläquivalente, je Achse zwei positive Ports.
    da: tuple
    lr: tuple
    clean: bool = True

def sample(phi, s=1, r=.98, dx=0., dy=0.):
    def pair(value):
        n = round(N * (1 + value) / 2)
        return (n, N - n)
    return Pilot(pair(s*r*cos(phi) + dx), pair(-s*r*sin(phi) + dy))

def angle(p, s):
    need(type(p) is Pilot and p.clean is True, 'PILOT_QUALITY')
    need(type(s) is int and s in (-1,1), 'BRANCH')
    def diff(v):
        need(type(v) is tuple and len(v) == 2 and
             all(type(n) is int and n >= 0 for n in v), 'COUNTS')
        need(N <= sum(v) <= 2*N, 'CHARGE')
        return (v[0]-v[1])/sum(v)
    x,y = diff(p.da), diff(p.lr)
    need(RMIN <= hypot(x,y) <= 1.005, 'RADIUS')
    return atan2(-s*y, s*x)

def reference(records):
    # Unabhängige +Verschiebung des V-Wegs vor dem Tausch, feste Portbelegung.
    need(len(records)==4, 'REFERENCE')
    for p, truth in zip(records, (0,pi/2,pi,-pi/2)):
        need(abs(wrap(angle(p,1)-truth)) <= EDGE, 'REFERENCE')

def lock(target, read_plus):
    # Keine Mischkennung und keine Beobachtungen aus dem Bestätigungslauf.
    need(isfinite(target), 'TARGET')
    theta = round(((target+pi)/4) / STEP) * STEP
    for j in range(MEASUREMENTS-2):
        error = wrap(angle(read_plus(theta), 1) - target)
        need(abs(error) <= .20, 'CAPTURE')
        if abs(error) <= .0015:
            return theta, j+1
        theta = round((theta - error/4) / STEP) * STEP
    raise Stop('UNLOCKED')

@dataclass(frozen=True)
class Gate:
    # Mikrosekunden relativ zum ersten Pilotbeginn. Zeiten sind ein Rechenbeispiel.
    windows_us: tuple = (0,1000,5500,95500,100000,101000)
    guards_clear: bool = False
    isolated: bool = False
    same_setting: bool = False
    settled: bool = False
    clock_ok: bool = False
    independent_reference: bool = False
    transfer_ok: bool = False
    speed_bound: float | None = None

def veto(target, s, before, after, g):
    # Auch mit realen Gates wäre dies bloss ein mathematischer Teiltest.
    need(type(g) is Gate and g.windows_us == Gate().windows_us and
         all(type(t) is int for t in g.windows_us), 'TIMING')
    for key in ('guards_clear','isolated','same_setting','settled','clock_ok',
                'independent_reference','transfer_ok'):
        need(getattr(g,key) is True, key)
    v = g.speed_bound
    need(type(v) in (int,float) and isfinite(v) and 0 <= v <= SPEED, 'DRIFT')
    need(isfinite(target), 'TARGET')
    a,b = (wrap(angle(p,s)-target) for p in (before,after))
    need(max(abs(a),abs(b)) <= EDGE, 'EDGE')
    # Widerspruch mit der vorgegebenen Geschwindigkeit, auch bei endlicher Belichtung.
    need(abs(wrap(a-b)) <= 2*(STAT+INST) + 2*TIME*v, 'INCONSISTENT')
    need(worst(v) <= LIMIT, 'BUDGET')
    return worst(v)

def algebra():
    # Unabhängige Jones-Rechnung beider Spalten durch die drei Platten.
    def plate(ab, h, d):
        a,b = ab
        c,t = cos(h),sin(h)
        u,v = a*c+b*t, (b*c-a*t)*cmath.exp(1j*d)
        return c*u-t*v, t*u+c*v
    cases = 0
    for k in range(361):
        theta = radians(k/4)
        phi = 4*theta - pi
        for s in (-1,1):
            v = (1/sqrt(2), s/sqrt(2))
            for h,d in ((pi/4,pi/2),(theta,pi),(-pi/4,pi/2)):
                v = plate(v,h,d)
            a,b = v
            u = -cmath.exp(-2j*theta)
            need(abs(a-u*s*cmath.exp(1j*phi)/sqrt(2))<1e-13 and
                 abs(b-u/sqrt(2))<1e-13, 'JONES')
            xy = 2*a.conjugate()*b
            need(abs(xy-s*cmath.exp(-1j*phi))<1e-13, 'SWAP_SIGN')
            need(abs(wrap(angle(sample(phi,s),s)-phi)) < 2e-8, 'ESTIMATOR')
            cases += 1
    return cases

def run():
    need(.01648 < worst(SPEED) < .01649, 'BASELINE')
    anchors = [sample(t) for t in (0,pi/2,pi,-pi/2)]
    reference(anchors)
    # Nur für diesen synthetischen Lauf alle externen Annahmen einschalten.
    g = Gate(Gate().windows_us, True,True,True,True,True,True,True, SPEED)
    max_reads, max_error, minus = 0, 0., 0
    for i in range(BLOCKS):
        # Feste Testreihenfolge, keine Randomisierung eines Laborplans.
        k = i%15
        target = radians(PROFILE[k])
        s = -1 if k in MIX and (i//15)%2 else 1
        minus += int(s<0)
        chi = .08*sin(.29*i)
        def plant(t):
            return 4*t-pi+chi
        theta, count = lock(target, lambda t: sample(plant(t)))
        max_reads = max(max_reads, count+2)
        # Synthetische Abtastfehler, jeweils kleiner als die Auslegungsgrenze.
        start = plant(theta)+.0007*cos(i)
        end = start+.0015*sin(i)
        a = sample(start,s,dx=EPS*.9,dy=-EPS*.9)
        b = sample(end,s,dx=-EPS*.9,dy=EPS*.9)
        bound = veto(target,s,a,b,g)
        # Separater Beobachter des Simulators. Kein Eingang der Regelung.
        for j in range(101):
            t = .1*j/100
            actual = start+(end-start)*t/.1 + .002*sin(pi*t/.1) + ZERO + TRANSFER
            err = abs(wrap(actual-target))
            need(err <= bound, 'TRAJECTORY')
            max_error = max(max_error,err)
    need(minus==300 and max_reads<=MEASUREMENTS, 'PROFILE')
    bad = []
    def must_stop(name,func):
        try:
            func()
        except Stop as e:
            need(str(e)==name, 'unexpected '+str(e))
            bad.append(name)
            return
        raise AssertionError('undetected '+name)
    p = sample(0)
    def test(x=p,y=p,h=g,s=1,t=0.):
        return veto(t,s,x,y,h)
    for key in ('guards_clear','isolated','same_setting','settled','clock_ok',
                'independent_reference','transfer_ok'):
        must_stop(key, lambda: test(h=replace(g,**{key:False})))
    for v in (None, -.1, float('nan'), float('inf'), .101):
        must_stop('DRIFT',lambda: test(h=replace(g,speed_bound=v)))
    must_stop('TIMING',lambda: test(h=replace(g,windows_us=(0,1000,999,95500,100000,101000))))
    must_stop('PILOT_QUALITY',lambda: test(y=replace(p,clean=False)))
    must_stop('PILOT_QUALITY',lambda: test(y=None))
    must_stop('COUNTS',lambda: test(replace(p,da=(-1,N+1))))
    must_stop('CHARGE',lambda: test(replace(p,da=(0,0))))
    must_stop('RADIUS',lambda: test(sample(0,r=.89)))
    must_stop('RADIUS',lambda: test(replace(p,lr=p.da)))
    must_stop('BRANCH',lambda: test(s=0))
    must_stop('EDGE',lambda: test(s=-1))
    must_stop('EDGE',lambda: test(y=sample(.00401)))
    must_stop('EDGE',lambda: test(x=sample(-.00401)))
    must_stop('TARGET',lambda: test(t=float('nan')))
    must_stop('INCONSISTENT',lambda: test(sample(-.0039),sample(.0039),replace(g,speed_bound=0.)))
    must_stop('CAPTURE',lambda: lock(0.,lambda t:sample(.21)))
    must_stop('UNLOCKED',lambda: lock(0.,lambda t:sample(.1)))
    must_stop('REFERENCE',lambda: reference([replace(a,lr=a.lr[::-1]) for a in anchors]))
    must_stop('REFERENCE',lambda: reference([sample(t+.011) for t in (0,pi/2,pi,-pi/2)]))
    test(sample(pi-.00399),sample(-pi+.00399),t=pi)
    test(sample(-.00399),sample(.00399))
    # Gleiche Piloten für zwei verschiedene Verläufe. Keine versteckte Erkennung behaupten.
    target = pi/2
    q = sample(target)
    predicted = test(q,q,t=target)
    spike = .10                     # sin² mit Dauer 90 ms, sonst identisch null
    peak = .5*abs(cos(target+spike)-cos(target))
    need(spike*pi/.090 > SPEED and peak > sin(predicted/2), 'COUNTEREXAMPLE')
    # Gemeinsame Konjugation von Stellglied und Monitor ist am Eigenpilot unsichtbar.
    fake = replace(sample(-target),lr=sample(-target).lr[::-1])
    test(fake,fake,t=target)
    need(fake==q, 'CONJUGATE')
    print('X6-QGC-02 | SYNTHETISCH | Hardware NOT_RUN | NOT_READY | P3 HOLD')
    print('Jones und beide Zweige:',algebra(),'Tests')
    print('Profil:',BLOCKS,'Bloecke, davon',minus,'Minus, maximal',max_reads,'Pilotfenster verwendet')
    print('Auslegung: %d Pilotfenster, n >= %d je Quadratur, alpha = %.3f'%(BLOCKS*MEASUREMENTS,N,ALPHA))
    print('Statistik %.6f mrad | Blindzeit %.3f ms | Drift %.3f mrad'%(STAT*1000,TIME*1000,TIME*SPEED*1000))
    print('Grenze %.6f mrad | %.6f nm OPD | %.6f Prozentpunkte'%(1000*worst(SPEED),810*worst(SPEED)/tau,100*sin(worst(SPEED)/2)))
    print('1 Prozentpunkt: %.6f mrad | %.6f nm OPD'%(1000*LIMIT,810*LIMIT/tau))
    print('Maximale Phase im synthetischen Raster %.6f mrad'%(max_error*1000))
    print('Negativtests:',len(bad),'gezielt gestoppt | zwei Winkelsprung-Grenzen bestanden')
    print('Unsichtbarer Puls %.3f rad/s Spitze | %.6f Prozentpunkte Fehler am Scheitel'%(spike*pi/.090,peak*100))
    print('Gemeinsame Phasenumkehr am Eigenpilot unsichtbar, separate Referenz erforderlich.')
    print('PASS | Nur der mathematische Stresstest. Keine physische Abnahme.')

if __name__=='__main__':
    if len(sys.argv)==2:
        with Path(sys.argv[1]).open(encoding='utf8',newline='') as f:
            rows=list(csv.DictReader(f))
        need(tuple(int(r['setting_id']) for r in rows)==tuple(range(15)) and
             tuple(int(r['phi_deg']) for r in rows)==PROFILE and
             all(r['input']==('mix' if k in MIX else 'plus') for k,r in enumerate(rows)),
             'PROFILE_SOURCE')
    else:
        need(len(sys.argv)==1, 'CLI')
    run()
