"""Envelope test on the existing two downstream positions. No ray tracing inside a crystal."""
from pathlib import Path
import json,math
R=Path(__file__).resolve().parent
g=json.loads((R/'q02_lab/Geometrie.json').read_text())
p=json.loads((R/'original/original/design_inputs.json').read_text())
def need(b):
    if not b:raise ValueError('envelopes')
def run():
    geom=g['bd_rectangles']
    y=geom['BD2'][1]
    d=g['rays']['locations_correct'][0]
    L=max(g['variants']['with_tap_fibre']['axial_spans'])
    lam=p['lambda_d_um']/1000
    f=8.; r=p['fiber_mfd_um']/2000
    w=lam*f/(math.pi*r)
    w*=math.hypot(1,(L-f)*math.pi*r*r/(lam*f*f))
    need(d==4 and y==4 and geom['BD1'][1]==d/2 and L==617.5)
    print('3w boundary in air, w %.7f mm. Constant envelope approximation.'%w)
    for paths in [(0,d),(0,d,2*d)]:
        for centre in (d/2,d):
            free=2*max(abs(i-centre)+3*w for i in paths)
            print('sites %s axis %.1f | width %.6f mm | margin at 10 mm %.6f mm'%(paths,centre,free,(10-free)/2))
            need((free<=10)==(len(paths)==2 and centre==2))
    print('HOLD | Original BD2 centre y=4 fails 10 mm even for 0 and 4.')
    print('Trial offset y=2 for BD2: retaining footprint, required aperture minimum shifts.')
    geom['BD2'][1]=2
    geom['REF']=[440,-58.5,40,70]
    def gap(a,b):return max(abs(a[i]-b[i])-(a[i+2]+b[i+2])/2 for i in (0,1))
    bounds=[max(v[i]+v[i+2]/2 for v in geom.values())-min(v[i]-v[i+2]/2 for v in geom.values()) for i in (0,1)]
    gaps=[gap(geom[a],geom[b]) for a in geom for b in geom if a<b]
    need(min(gaps)==2.5 and len(gaps)==136 and bounds==[680,195])
    print('Offset envelope',bounds,'min gap',min(gaps),'pairs',len(gaps))
    print('No side-light clearance at 10 mm. No mount, beam-dump or internal clearance validated.')
if __name__=='__main__':run()
