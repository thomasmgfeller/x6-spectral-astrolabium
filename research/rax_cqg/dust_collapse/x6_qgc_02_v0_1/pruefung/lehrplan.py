"""Optional 1:1 A4 print template. Requires ReportLab. All dimensions in mm."""
from pathlib import Path
import json
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
root=Path(__file__).resolve().parent
g=json.loads((root/'q02_lab/Geometrie.json').read_text())
rect=g['bd_rectangles']
rect['REF']=[440,-58.5,40,70]
def color(s):return HexColor('#'+s)
navy='14374a';teal='00685f';grey='406079';amber='954619'
c=Canvas(str(root/'X6_QGC_02_Stellprobe.pdf'),pagesize=A4,invariant=1)
c.setTitle('X6-QGC-02 | Stellprobe FC_A+ | 1:1')
c.setAuthor('X6 Spectral Astrolabium')
def line(x,y,u,v,col=navy,width=.22):
    c.setStrokeColor(color(col));c.setLineWidth(width)
    c.line(x,y,u,v)
def text(x,y,t,size=3.2,ink=navy,bold=False,align='l'):
    c.setFillColor(color(ink));c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    {'c':c.drawCentredString,'r':c.drawRightString,'l':c.drawString}[align](x,y,t)
for j in range(4):
    c.saveState();c.scale(mm,mm);a=170*j
    text(15,281,'X6-QGC-02    /    MTP-P0     +     FC_A+',3.5,teal,True)
    text(195,281,f'{j+1} / 4',3.5,teal,True,'r')
    line(15,278,195,278,teal,.55)
    text(15,268,f'Stellprobe    {a} bis {a+170} mm',6,navy,True)
    text(195,269,'A4    /    1:1    /    HOLD',3.4,amber,True,'r')
    text(15,261,'Bei 100 % ohne Seitenanpassung drucken. Beide Kontrollstrecken müssen je 100 mm messen.')
    text(15,255,'An den Kreuzen überlappen. Die Seitenkante ist kein Bezug. Grundriss ohne Bohrbild oder Einhausung.')
    for x in [20,190]:
        for y in [43,246]:
            line(x-3,y,x+3,y);line(x,y-3,x,y+3)
        text(x,238.5,f'{a+x-20}',3,grey,False,'c')
    c.saveState();c.translate(20-a,140.5)
    path=c.beginPath();path.rect(a-5,-95,180,198);c.clipPath(path,stroke=0)
    c.setLineWidth(.2);c.setStrokeColor(color(navy));c.rect(0,-93.5,680,195)
    for i in range(0,681,10):
        line(i,-93.5,i,-93.5+(4 if i%50==0 else 2),grey,.17)
        if i%50==0:text(i,-87,str(i),2.8,grey,False,'c')
    for i in (a,a+170):
        c.setDash(1,2);line(i,-93.5,i,101.5,grey,.13);c.setDash()
    for k,(x,y,w,h) in rect.items():
        fill='fbe8ca' if k in ('REF','Test','Tap') else ('d1ebe5' if k.startswith('BD') else 'e9f0f3')
        c.setStrokeColor(color(navy));c.setFillColor(color(fill));c.setLineWidth(.22)
        c.rect(x-w/2,y-h/2,w,h,fill=1)
        label={'Wt':'W(theta)'}.get(k,k)
        dy=9 if k!='REF' else -12
        tx = {'BD1':185,'Q-':349,'Qa':518}.get(k,x)
        if a < tx < a+170:
            text(tx,y+dy,label,3.8,navy,True,'c')
            text(tx,y+dy-4.5 if dy<0 else y+dy+5,f'{w:g} x {h:g}',2.7,grey,False,'c')
        if k=='BD2':
            c.setDash(1.3,1);line(x-w/2,2-h/2,x+w/2,2-h/2,amber,.38)
            line(x-w/2,2+h/2,x+w/2,2+h/2,amber,.38);c.setDash()
    for p,q in [((35,0),(360,0)),((150,0),(205,4)),((205,4),(645,4)),((360,0),(420,4)),((590,4),(590,66.5)),((440,4),(440,-58.5))]:
        line(*p,*q,teal,.33)
    c.restoreState()
    line(15,72,15,172,navy,.28)
    for y in [72,172]:line(13,y,17,y)
    c.saveState();c.translate(13,122);c.rotate(90);text(0,0,'100 mm',3,navy,True,'c');c.restoreState()
    line(20,33,120,33,navy,.28)
    for i in range(11):line(20+10*i,31.5,20+10*i,34.5)
    text(70,27,'100 mm',3.2,navy,True,'c')
    text(195,32,'680 x 195 mm    /    z = 75 mm',3.3,navy,True,'r')
    text(15,19,'BD2 gestrichelt bei y = 2 mm als Variante. Nennlage y = 4 mm. Lichtwege schematisch.',3.1,grey)
    text(15,13,'Nur für die Platzprüfung. Reale Halter, Verfahrwege, Freiräume und Schutz müssen separat geprüft werden.',3.1,grey)
    c.restoreState();c.showPage()
c.save()
