"""X6-QGC-03. Vergleich eines manuellen Winkelhalters mit dem QGC-02-Szenario."""
import argparse
import hashlib
import json
import math
from pathlib import Path

# Wörtliche Millimeterangaben der Zeichnung 20029401 und Nennwerte der Kataloge.
depth, full, reach = 15.9, 61.2, 38.1
plate, dim_tol, edge = 15., 0.1, 2.
seat, free, cell = 25.4, 20.6, 25.4
sens_deg = 0.1

# Bezugsdaten von X6-QGC-02, Achsenabstände und Hüllrechtecke in mm.
fixed = ('Q+','Q-','Wmix')
neighbours = {'Q+': ('Test','Wt'), 'Q-': ('Wt','BD2'), 'Wmix': ('Tap','Qa')}
pads = {'Test':[227.5,2,35,50], 'Q+':[265,2,35,50], 'Wt':[302.5,2,35,50],
        'Q-':[340,2,35,50], 'BD2':[390,4,60,40], 'Tap':[440,4,35,50],
        'Wmix':[477.5,4,35,50], 'Qa':[515,4,35,50]}
need = 9.080555  # QGC-02 Oeffnung.txt, beide Wege um y=2 mm, 3w
base = 'research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/'
def check(ok, why):
    if not ok:
        raise ValueError(why)

def originals(root):
    def read(f,sha):
        raw=(root/base/f).read_bytes()
        check(hashlib.sha256(raw).hexdigest()==sha,f)
        return raw
    geom=json.loads(read('q02_lab/Geometrie.json','a74b43302370434385eadf9fbbcc76369c1d1a990abd39ae3c2eaf1423c737bb'))
    check(all(row==geom['bd_rectangles'][k] for k,row in pads.items()),'rectangles')
    parts=json.loads(read('Stueckliste.json','1e820bae5f6d4ee02ced0f310ac89936cdb5e81360ded0dd2dcb57297eea3868'))
    bom={d['id']:d for d in parts['items']}
    check(bom['K']['qty']==3 and bom['R']['qty']==4, 'K/R')
    check(bom['W']['reference_candidate']=='WPA03-H-810' and
          bom['Q']['reference_candidate']=='WPA03-Q-810','waveplates')
    out=read('Oeffnung.txt','63eb3312e65fa50e01cc6ef295c993333b2a72dc7f672aa3d63dd33f751c2faa')
    check(('sites (0, 4) axis 2.0 | width %.6f mm'%need).encode() in out,'optics')

def run():
    check(seat==cell and free>need,'nominal diameter')
    print('X6-QGC-03 | 9401-M | Nennvergleich in mm | Hardware NOT_RUN')
    print('WPA03 aussen %.1f | Aufnahme %.1f | Halteröffnung %.1f'%(cell,seat,free))
    print('Halterreserve radial bei 3w-Doppelbündel %.6f'%((free-need)/2))
    lower=plate-dim_tol-edge
    check(need<lower<free,'aperture')
    print('WPA03 Katalog-Untergrenze mit D-Toleranz %.1f | radiale Reserve %.6f | Istwert offen'%
          (lower,(lower-need)/2))
    for i in fixed:
        x,y,L,W=pads[i]
        gaps=[abs(x-pads[j][0])-(depth+pads[j][2])/2 for j in neighbours[i]]
        check(all(math.isclose(gap,12.05) for gap in gaps),i)
        check(math.isclose((L-depth)/2,9.55),'centred')
        check(reach>W/2 and full>W and full-reach<W/2,'lever')
        print('%-4s x=%5.1f y=%3.1f | Reserve ±%.2f axial | Abstände %.2f / %.2f'%
              (i,x,y,(L-depth)/2,*gaps))
    width=pads['Q+'][3]
    print('Gezeichneter Hebel | Überstand über den Feldrand %.1f | Gesamtbreite abzüglich Feld %.1f'%
          (reach-width/2,full-width))
    print('Bei Wt und sonst 35 mm Nachbarfeld | axial maximal %.1f mm bei unverändertem 2.5-mm-Abstand'%(
        2*(37.5-2.5)-35))
    print('Wenn beide Wt-Nachbarn nur die gezeichnete Dicke belegen | axial maximal %.1f mm'%(
        2*(37.5-2.5)-depth))
    # Alternative Kontrolle der separat gerundeten Zollzahlen aus derselben Zeichnung.
    check(2.40*25.4>width and 1.50*25.4>width/2 and .63*25.4<35,'inch dimensions')
    print('Gegenprobe mit Zollmassen | Breite %.3f | Hülltiefe %.3f | gleiche Entscheidung'%
          (2.40*25.4,.63*25.4))
    print('Hypothetisches %.1f°-Raster an Wt | Phasenrundung bis %.6f mrad'%(sens_deg,4000*math.radians(sens_deg/2)))
    print('Hebel seitlich ausserhalb des Einzelfelds | tatsächliche Kollision offen | Montage HOLD')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path)
    opts=parser.parse_args()
    if opts.repo:
        originals(opts.repo)
    run()
