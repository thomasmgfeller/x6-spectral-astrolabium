"""X6-QGC-04 M2, four vector tiles for A4. Optional PDF build needs ReportLab."""
from pathlib import Path
import csv
from itertools import combinations
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'X6_QGC_04_Stellprobe.pdf'
SEAMS=(0,190,381.25,571.25,762.5)
Y0=140.5
CROSS=(44.5,244.5)
BLEED=1.0
NAVY='#123449'
TEAL='#00685F'
STEEL='#3C6076'
OCHRE='#984316'
MIST='#EEF4F6'
def need(b,why):
    if not b:raise ValueError(why)
with (ROOT/'M2.csv').open(encoding='utf-8') as f:
    rows=list(csv.DictReader(f))
g={r['station']:tuple(float(r[k+'_mm']) for k in ('x','y','width_x','width_y')) for r in rows}
need(len(g)==len(rows)==19 and all(r['release']=='HOLD' and float(r['beam_z_mm'])==75 for r in rows),'status')
need([min(v[k]-v[k+2]/2 for v in g.values()) for k in (0,1)]==[0,-93.5],'lower')
need([max(v[k]+v[k+2]/2 for v in g.values()) for k in (0,1)]==[762.5,101.5],'upper')
need(min(max(abs(a[k]-b[k])-(a[k+2]+b[k+2])/2 for k in (0,1))
         for a,b in combinations(g.values(),2))==2.5,'field clearance')
need(CROSS[1]-CROSS[0]==200 and SEAMS[-1]==762.5,'scale')
def num(v):return ('%g'%v).replace('.',',')
def page_x(x,a,b):return 105+x-(a+b)/2
def line(x,y,X,Y,colour=NAVY,w=.22):
    c.setStrokeColor(HexColor(colour));c.setLineWidth(w);c.line(x,y,X,Y)
def label(x,y,msg,size=3.15,colour=NAVY,bold=False,align='c',width=None):
    font='Helvetica-Bold' if bold else 'Helvetica'
    if width is not None:need(stringWidth(msg,font,size)<=width,(msg,width))
    c.setFillColor(HexColor(colour));c.setFont(font,size)
    {'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,y,msg)
def cross(x,y):
    line(x-2,y,x+2,y,NAVY,.18);line(x,y-2,x,y+2,NAVY,.18)
    c.setStrokeColor(HexColor(NAVY));c.setLineWidth(.16);c.circle(x,y,1.3,stroke=1,fill=0)
def mark_dimensions(x,y,w,h,k,tx,limit):
    # Place text away from the two deflected axes and the split in BD1.
    side=1 if k!='REF' else -1
    off=12 if k in ('O1','REF') else 9
    if k=='PBS':
        label(tx,y-10,k,4.05,NAVY,True,width=limit)
        label(tx,y-16,num(w)+' × '+num(h),3,STEEL,True,width=limit)
        label(tx,y-21,'x '+num(x)+'   y '+num(y),2.65,STEEL,width=limit)
    else:
        label(tx,y+side*off-1.2,k,4.05,NAVY,True,width=limit)
        label(tx,y+side*(off+6)-1,num(w)+' × '+num(h),2.95,STEEL,True,width=limit)
        if k in ('O1','REF'):
            label(tx,y+side*(off+12)-1,'x '+num(x)+'   y '+num(y),2.65,STEEL,width=limit)
        else:
            if k=='Tap': tx-=8.5;limit=15
            label(tx,y-10,'x '+num(x),2.85,STEEL,width=limit)
            label(tx,y-15,'y '+num(y),2.85,STEEL,width=limit)
def draw_fields(a,b,seen):
    c.saveState();c.translate(page_x(0,a,b),Y0)
    path=c.beginPath();path.rect(a-BLEED,-94,b-a+2*BLEED,196);c.clipPath(path,stroke=0)
    c.setLineWidth(.2);c.setStrokeColor(HexColor(STEEL));c.rect(0,-93.5,762.5,195)
    for k,(x,y,w,h) in g.items():
        if x+w/2<a-BLEED or x-w/2>b+BLEED: continue
        fill='#D1EBE5' if k.startswith('BD') else ('#FCEBCD' if k in ('T0','Test','D','Tap','REF') else MIST)
        c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(NAVY));c.setLineWidth(.23)
        c.rect(x-w/2,y-h/2,w,h,fill=1)
        if a<x<b:
            seen.append(k)
            l=max(x-w/2,a);r=min(x+w/2,b)
            mark_dimensions(x,y,w,h,k,(l+r)/2,r-l-1)
    # Schematic beam centre lines only. Three outlet locations up to D.
    for coords in [(35,0,457.5,0),(147.5,0,207.5,4),(207.5,4,727.5,4),
                   (397.5,0,457.5,4),(665,4,665,66.5),(515,4,515,-58.5)]:
        line(*coords,TEAL,.31)
    c.setDash(1.2,.8)
    for coords in [(397.5,4,457.5,8),(457.5,8,477.5,8),(457.5,0,477.5,0)]:
        line(*coords,OCHRE,.31)
    c.setDash()
    for y in (0,8):line(477.5,y-1.1,477.5,y+1.1,OCHRE,.5)
    # The seam through BD1 is intentional. No partial labels are printed.
    for x in (a,b):
        if x not in (0,762.5):
            c.setDash(.7,1.8);line(x,-93.5,x,101.5,STEEL,.15);c.setDash()
    c.restoreState()
def build():
    global c
    c=Canvas(str(OUT),pagesize=A4,invariant=1,pageCompression=1)
    c.setTitle('X6-QGC-04 | M2 | Stellprobe 1:1 | HOLD')
    c.setAuthor('X6 Spectral Astrolabium')
    c.setViewerPreference('PrintScaling','None')
    seen=[]
    for j,(a,b) in enumerate(zip(SEAMS,SEAMS[1:]),1):
        c.saveState();c.scale(mm,mm)
        left,right=page_x(a,a,b),page_x(b,a,b)
        need(min(left,210-right)>=9 and right-left==b-a,'tile')
        label(10,283,'X6-QGC-04    /    MTP-P0    /    M2',3.5,TEAL,True,'l')
        label(200,283,'FELDPLAN     '+str(j)+' / 4',3.5,TEAL,True,'r')
        line(10,280,200,280,TEAL,.55)
        label(10,270,'Stellprobe    '+num(a)+' bis '+num(b)+' mm',6,NAVY,True,'l',145)
        label(200,270.5,'A4    /    1:1    /    HOLD',3.65,OCHRE,True,'r')
        label(10,262.7,'Mit 100 % ohne Seitenanpassung drucken. Skala waagrecht 100 mm und Kreuzabstand senkrecht 200 mm prüfen.',3.2,NAVY,False,'l',190)
        label(10,256.9,'Blätter 1 bis 4 von links nach rechts im Durchlicht überlappen. Beide Kreuzpaare gleicher x-Werte zur Deckung bringen.',3.2,NAVY,False,'l',190)
        label(10,249.2,'x = '+num(a),2.95,STEEL,True,'l')
        label(200,249.2,'x = '+num(b),2.95,STEEL,True,'r')
        label(105,249.2,'Feldbreite × Feldtiefe    /    x, y am Feldzentrum    /    mm',3,STEEL)
        draw_fields(a,b,seen)
        for x in (left,right):
            for y in CROSS: cross(x,y)
        line(12,35,112,35,NAVY,.27)
        for i in range(11):
            h=2.2 if i in (0,5,10) else 1.25
            line(12+10*i,35-h,12+10*i,35+h,NAVY,.24)
        label(12,28,'0',3,STEEL,True)
        label(62,28,'50',3,STEEL,True)
        label(112,28,'100 mm',3,STEEL,True)
        label(200,34,'762,5 × 195 mm    /    z = 75 mm',3.55,NAVY,True,'r')
        label(200,28,'Passkreuze vertikal 200 mm',3,STEEL,False,'r')
        line(10,24,200,24,TEAL,.25)
        label(10,18.5,'HOLD    /    Keine Bohrpunkte. Nur Platzprüfung. Halter, Schwenkraum, Anschlüsse und Einhausung separat prüfen.',3.1,OCHRE,True,'l',190)
        note=['BD1 läuft auf Blatt 2 weiter.','BD1 beginnt auf Blatt 1. Wt bezeichnet die Phasenplatte.','D ist für die Seitenabschlüsse vorgesehen.','O0 verläuft geradeaus, O1 quer.'][j-1]
        label(10,12.7,'Lichtwege schematisch. '+note,3.15,STEEL,False,'l',190)
        c.restoreState();c.showPage()
    need(sorted(seen)==sorted(g.keys()),'not all labels shown once')
    c.save()
if __name__=='__main__':build()
