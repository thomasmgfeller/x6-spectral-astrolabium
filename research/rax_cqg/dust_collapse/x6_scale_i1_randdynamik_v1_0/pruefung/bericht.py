# SPDX-License-Identifier: Apache-2.0
"""Druckfassung der Untersuchung I1.11. Nur zum Neusatz ausserhalb des Prüfordners."""
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
from textwrap import dedent
from math import atan2,cos,sin,pi
font=Path('/usr/share/fonts/truetype')
for name,path in [('D','dejavu/DejaVuSans.ttf'),('B','dejavu/DejaVuSans-Bold.ttf'),('L','artifacts/lato/Lato_700Bold.ttf')]:
    fm.registerFont(TTFont(name,str(font/path)))
W,H=A4
f=canvas.Canvas('X6_SCALE_I1_Randdynamik.pdf',pagesize=A4,invariant=1)
f.setTitle('X6-SCALE I1.11 | Physikalische Bedingungen am geteilten Rand')
f.setAuthor('X6 Spectral Astrolabium')
blue='#102F43'; green='#00695D'; rust='#A43F22'; muted='#465F70'; mint='#DFF3EC'
light='#F0F5F6'; rule='#C9D9DD'; white='#FFFFFF'; sand='#FFEBDA'
M=43; V=W-2*M
cc=colors.HexColor
def rect(x,y,w,h,col,r=0):
    f.setFillColor(cc(col))
    f.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
def tx(x,y,s,size=10,col=blue,face='D',align='l'):
    s=str(s)
    assert all(ord(c) in fm.getFont(face).face.charWidths for c in s), (face,s)
    f.setFont(face,size);f.setFillColor(cc(col))
    w=fm.stringWidth(s,face,size)
    a=x-(w/2 if align=='c' else w if align=='r' else 0)
    assert a>=7 and a+w<=W-7,(s,a,w)
    f.drawString(a,H-y,s)
def line(a,b,c,d,col=rule,size=.7):
    f.setStrokeColor(cc(col));f.setLineWidth(size)
    f.line(a,H-b,c,H-d)
def wrap(s,width,size=10.15,face='D'):
    result=[]
    for word in s.split():
        if not result or fm.stringWidth(result[-1]+' '+word,face,size)>width:result.append(word)
        else:result[-1]+=' '+word
    return result
def start(n,subject,title):
    global y,page
    page=n
    key=str(n)
    f.bookmarkPage(key);f.addOutlineEntry(title,key)
    tx(M,33,'X6-SCALE    /    CST-DUST',10,green,'L')
    tx(W-M,33,'I1.11     ·     22. Dezember 2026',9,muted,'D','r')
    line(M,44,W-M,44)
    tx(M,71,'0'+key+'     /     '+subject.upper(),10,green,'L')
    size=min(26,V/fm.stringWidth(title,'L',1))
    tx(M,105,title,size,blue,'L')
    y=124
def end(ref):
    print('Seite',page,'bis',y)
    assert y<=761,(page,y)
    tx(M,772,ref,8.4,muted)
    line(M,786,W-M,786)
    tx(M,807,'X6 Spectral Astrolabium     ·     Interner Modelltest     ·     P3 HOLD',8.2,muted)
    tx(W-M,807,str(page)+' / 6',9,green,'B','r')
    f.showPage()
def p(s,size=10.05,col=blue):
    global y
    for t in wrap(s,V,size):
        tx(M,y+size,t,size,col)
        y+=size*1.42
    y+=9
def head(s):
    global y
    y+=6
    tx(M,y+13,s,14.5,green,'L')
    y+=24
def box(title,s,warn=False):
    global y
    a=wrap(s,V-28,10)
    h=39+len(a)*14
    rect(M,y,V,h,sand if warn else mint,6)
    tx(M+14,y+18,title,11.7,rust if warn else green,'L')
    for k,t in enumerate(a):tx(M+14,y+35+14*k,t,10)
    y+=h+11
def tab(cols,rows,ratios,sz=9.35,align=None):
    global y
    assert sum(ratios)==100
    for j,row in enumerate([cols]+rows):
        x=M
        rect(x,y,V,25,blue if not j else (light if j%2 else white))
        for i,v in enumerate(row):
            w=V*ratios[i]/100
            a=align[i] if align else 'l'
            face='B' if not j else 'D'
            ds=min(sz,(w-14)/fm.stringWidth(v,face,1))
            assert ds>=7.5,(v,ds)
            tx(x+7 if a=='l' else x+w-7,y+16.5,v,ds,white if not j else blue,face,a)
            x+=w
        y+=25
    line(M,y,W-M,y)
    y+=12
def eq(s):
    global y
    rect(M,y,V,33,light,4)
    tx(W/2,y+21,s,min(12,V*.94/fm.stringWidth(s,'B',1)),blue,'B','c')
    y+=44

def schritt(n,titel,text):
    global y
    yy=y
    rect(M,y+2,26,26,green,5)
    tx(M+13,y+20,n,11,white,'B','c')
    tx(M+38,y+12,titel,12.3,blue,'L')
    y+=19
    for a in wrap(text,V-40,9.95):
        tx(M+38,y+10,a,9.95)
        y+=14
    y+=13

start(1,'Ergebnis','Was schützt Uhr 3 und Gewicht 19?')
p('Die ursprüngliche Wirkung lässt mehrere Antworten zu. Ein mechanischer Teiler kann beide frühen Werte schützen, wenn er genau ein veränderliches Signal vom ursprünglichen Ausgang empfängt und beide neuen Enden darauf reagieren.',11.3)
box('Ergebnis für die offene Variante A','Bei fester Einzelregel I1.6 bleibt je Stamm genau eine Verknüpfung übrig. Das lässt sich an der Reaktion des Ausgangs zeigen, ohne die Werte bei 3 und 19 vorzugeben.')
def node(x,dy,w,t,sub,col=light):
    rect(x,y+dy,w,53,col,7)
    tx(x+w/2,y+dy+21,t,10,blue,'B','c')
    tx(x+w/2,y+dy+38,sub,9.1,blue,'D','c')
def arrow(x,a,x2,b):
    line(x,y+a,x2,y+b,green,1.6)
    theta=atan2(b-a,x2-x)
    for s in (-1,1):line(x2,y+b,x2-6*cos(theta+s*.5),y+b-6*sin(theta+s*.5),green,1.5)
y+=3
node(M,32,138,'Einzelregel I1.6','eine Randreaktion')
node(M+179,32,145,'Späte Wahl','Gerät mit zwei Moden',mint)
node(W-M-134,0,134,'Ausgang A','halbes Gewicht')
node(W-M-134,64,134,'Ausgang B','halbes Gewicht')
arrow(M+140,58,M+176,58)
arrow(M+327,58,W-M-137,27)
arrow(M+327,58,W-M-137,91)
y+=129
p('Die Zeichnung zeigt die Einstellung mit Teilung. Der Eingang ist eine Rechengrösse am Rand. Es wird kein weiteres Ereignis zwischen Stamm und Ausgänge eingesetzt.',9.4,muted)
tab(['Stamm','Geprüfte Paare','Treffer','Direkte Eltern jedes Endes'],[
['N25','102 378','1','23'],['N26','119 316','1','11, 13, 23 und 24']],[16,25,14,45])
p('Die Zählung erfasst alle ungeordneten Paare möglicher Vorgängermengen, einschliesslich leerer und identischer Mengen. Bei jedem Treffer können die beiden Enduhren verschieden sein. Ihr Mittel ist die bisherige Endzeit.')
head('Wie weit trägt die Erklärung?')
p('Der Nachweis gilt für ein erweitertes klassisches Modell. Das Gerät besitzt eine eigene Hamiltonfunktion. Der gemeinsame Eingang, die freie Bedienung und die ursprüngliche Kalibrierung sind zusätzliche physikalische Annahmen.')
p('Ein realer Messversuch, die Entstehung der Schnittstelle aus X6 und eine externe Replikation stehen aus. Die P3-Freigabe bleibt gesperrt.',10.1,rust)
end('Grundlage    I1.10, GitHub #607    /    Beweis und Prüfer im Begleitarchiv')
start(2,'Kausalität','Wo lässt sich die Teilung wählen?')
p('Die Ereignisse 3 und 19 liegen auf getrennten Zweigen. Die Nummer eines Ereignisses sagt nicht, ob es beide Aufzeichnungen kennen kann. Entscheidend sind die gerichteten Wege der Ordnung.')
tab(['Stamm','Nach 3 und 19 im Stamm','Davon vor dem Einzelende'],[
['N25','7, 8, 9, 10, 23','23'],['N26','7, 8, 9, 10, 23, 24','23 und 24']],[15,40,45])
p('Bei 23 treffen die Wege über 4, 5 oder 6 von der einen Seite und über 21 von der anderen ein. Dasselbe gilt bei 24 in N26. Der Zweig über 7 erreicht das ursprüngliche Ende nicht.')
head('Drei verschiedene Aufgaben')
schritt('1','Den Eingang vorbereiten','Der Modus, die Quellen, die frühe Schalterstellung und der Stellwert W bestimmen die Referenz. Der Schalter bei 2 bleibt beim Vergleich unverändert.')
schritt('2','Den späten Schalter bedienen','In N25 kann 23 das Bit weitergeben. In N26 sind 23 und 24 austauschbar. Man kann ihre Bits symmetrisch über die Parität auswerten. Bei ruhendem zweitem Bit wählt ein externer Eingriff die Einstellung.')
schritt('3','Jeden vorbereiteten Fall weiterführen','Beide Einstellungen müssen für jede zugelassene Vorbereitung funktionieren. Auf Seite 4 wird dafür ein verlustfreies Gerät mit einem zulässigen Zeitintervall angegeben.')
head('Warum ein erreichbarer Schalter nicht genügt')
p('In N25 haben 171 Paare einen Schaltort, der auch den Einzelabschluss erreicht. In N26 sind es 1 161. Dazu gehören die stationären Gegenbeispiele V0 und V1 aus I1.10. Dort können die früheren Werte trotz gemeinsamer Wege abweichen.')
box('Kontrolle gegen nachträgliche Auswahl','Man würfelt ein frühes und ein spätes Bit unabhängig. Wer nur übereinstimmende Paare behält, erzeugt einen perfekten Zusammenhang. Die identische Annahmequote von 50 % bei jeder späten Einstellung verhindert diese Verzerrung nicht.',True)
p('Ein Schaltort ermöglicht also die Übertragung. Aus seiner Lage folgt weder die Unabhängigkeit der Wahl noch die Vollständigkeit der Fortsetzungen.',9.7,muted)
end('Nachweis    orte/schalterorte.md    /    Rechnerische Kontrolle    orte/schalterorte.py')
start(3,'Beweis','Warum ein Eingang die Eltern festlegt')
p('Für einen möglichen Ausgang mit Gewicht w, Zeit t und Vorgängermenge P bezeichne cᵢ die Kopplung von i zum Ende. Bei 0, 1, 2 oder 3 Zwischenereignissen beträgt sie 1, −9, 16 oder −8. Ohne Verbindung und ab vier Zwischenereignissen ist sie null.')
eq('Π = −w Σᵢ cᵢ (t − tᵢ)          δΠ = w Σᵢ cᵢ δtᵢ')
p('Π ist die Ableitung der dimensionslosen Staubwirkung nach der offenen Endzeit. Die zweite Formel prüft, wie sich dieser Randimpuls bei kleinen Änderungen der Stammuhren verhält. Gewichte und Endzeit bleiben dabei fest. Die Rechnung erfolgt vor einer erneuten stationären Lösung.')
head('Der entscheidende Schritt')
p('Erhält der Teiler nur den ursprünglichen Impuls, kann er auf eine Änderung, die diesen Impuls unverändert lässt, nicht reagieren. Die Kettenregel macht daraus eine prüfbare Bedingung. Der Vektor a der neuen Kopplungen muss parallel zum Vektor x der Einzelregel sein. Zudem muss jedes Ende ansprechen.')
eq('D = ‖x‖² ‖a‖² − (x · a)² = 0          und          ‖a‖ > 0')
p('Die Prüfung verwendet die Uhren 4, 5, 6, 7, 11, 12, 13, 14, 16, 18, 21, 23 und in N26 zusätzlich 24. Für die unbekannten neuen Eltern werden alle nach unten abgeschlossenen Mengen getestet.')
tab(['Stamm','Mengen','Stumm','Nicht parallel','Passend'],[['N25','452','30','421','1'],['N26','488','30','457','1']],[19,19,18,26,18])
p('Für falsche, ansprechende Vektoren ist der kleinste relative quadratische Anpassungsfehler D / (‖x‖² ‖a‖²) gleich 21 189 / 126 814 in N25 und 1 / 325 in N26. Die zweite Grenze wird erreicht, wenn die ursprünglichen Eltern um 18 ergänzt werden.')
box('Vom Anschluss zu den frühen Werten','Die zwei Endbeiträge addieren sich zum Beitrag eines einzelnen Endes mit mittlerer Uhrzeit. Die Zeitordnung bleibt erhalten. Weil die Einzelregel genau eine zulässige Lösung besitzt, stimmen alle Stammfelder überein. Das schliesst Uhr 3 und Gewicht 19 ein.')
p('Diese Folgerung benötigt weder einen vorgegebenen frühen Messwert noch eine Annahme über seine Häufigkeit.',9.7,muted)
end('Nachweis    rand.md, Abschnitte 1 und 2    /    Rechnerische Kontrolle    antwortkanal.py')
start(4,'Gerät','Ein verlustfreies mechanisches Modell')
p('Zwei klassische Schwingungsmoden tragen je ein Paar Q und P. Der Teiler verwendet die Skalierung Q = √w t und P = Π / √w. Bei festem Gewicht ist damit P dQ = Π dt. Die Gerätezeit ist ein eigener Parameter. Für die späte Wahl e = 0 oder 1 setzen wir')
eq('Hₑ = ω H₀ + e (ω / 8) J          mit          ω > 0')
p('Hier sind H₀ = (Q₁² + Q₂² + P₁² + P₂²) / 2 und J = Q₁P₂ − Q₂P₁. Wegen |J| ≤ H₀ ist die Hamiltonfunktion nach unten beschränkt. Die Schwingung und die Drehung der beiden Moden vertauschen. Nach einer Periode ist die Schwingung wieder am Anfang.')
head('Eine Drehung um 45 Grad')
p('Ohne Teilung bleibt die zweite Mode im Gerät. Mit Teilung entstehen für jede der Grössen Q und P die Ausgaben (erste − zweite) / √2 und (erste + zweite) / √2. Bleibt die zweite Eingabe unter der Anregung fest, reagieren beide Ausgänge gleich stark.')
p('Sei T die Einzeluhr und C die Summe aller Endkopplungen. Die Hilfsmode erhält die Koordinate √w u und den Impuls −C √w u. Bei u = 0 ist sie leer. Für u ungleich null ist diese Vorbereitung erforderlich. Mit je halbem Endgewicht folgt')
eq('tₐ = T − u          tᵦ = T + u          (tₐ + tᵦ) / 2 = T')
p('Die Randimpulse sind (Π + w C u) / 2 und (Π − w C u) / 2. Sie stimmen exakt mit den Ableitungen der beiden neuen Staubspalten überein. C beträgt −27 in N25 und −4 in N26.')
head('Woher die Normierung kommt')
p('Die Einzeluhr liegt in allen sechs Eingabebereichen um mehr als 1,9 über dem spätesten Vorgänger. Für jeden Betrag von u bis 1 bleibt daher ein Abstand über 0,9. Jede vorbereitete Eingabe kann in beiden Einstellungen weiterlaufen.')
box('Vollständige Weitergabe','Für jede normierte Verteilung von u auf diesem Intervall entsteht wieder Gesamtwahrscheinlichkeit eins. Der Grund ist die überall definierte Weitergabe ohne Aussortierung. Die Erhaltung des Phasenraumvolumens allein würde dies nicht garantieren.')
p('Das Modell gleicht zulässige Randdaten ab. Die mikroskopische Kopplung an die Staubumgebung und die Arbeit des Schalters sind noch offen.',9.7,muted)
end('Nachweis    rand.md, Abschnitte 3 und 4    /    Rechnerische Kontrolle    teiler.py')
start(5,'Kalibrierung','Vier Uhren reichen für beide Stämme')
p('Für den Energietest werden nur vier Uhren in einer Rechenkopie verschoben. Multipliziere den gemeinsamen kleinen Schritt mit den angegebenen Faktoren.')
tab(['Uhr','Faktor','Kopplung N25','Kopplung N26'],[['6','1','−9','−8'],['11','6','0','1'],['13','4','0','1'],['18','4','0','0']],[16,20,32,32])
p('Die Summe der Produkte aus Faktor und Kopplung ergibt r = −9 in N25 und r = +2 in N26. Weil Uhr 18 ursprünglich nichts beiträgt, fällt eine zusätzliche Verbindung auf.')
eq('η = (rₐ² + rᵦ²) / (2 r²)          Sollwert 1')
p('Der Faktor 2 folgt aus den halben Gewichten. Geprüft wird je Ordnung die Energie der Änderung bei festgehaltenen Endzeiten. Mittelwerte über Ordnungen genügen nicht.')
tab(['Anregung für 6, 11, 13, 18','Treffer N25','Treffer N26'],[
['1, 6, 4, 4','1','1'],['1, 6, 4, 0','3','3'],['1, 1, 1, 1','21','28']],[50,25,25])
box('Abstand zum nächsten falschen Paar','Im ersten Versuch beträgt der kleinste Abstand von η zu 1 bei einem anderen Paar 5/162 in N25 und 1/8 in N26. Das sind rund 3,09 % und 12,50 %. Die Summe aus gemessener Abweichung und gesichertem Gesamtfehler muss strikt unter der jeweiligen Grenze liegen.')
head('In welchem Sinn sind vier minimal?')
p('Alle 2 325 gemeinsamen Auswahlen von höchstens drei Uhren aus den Indizes 0 bis 23 lassen in mindestens einem Stamm eine zweite, identisch reagierende Spalte zu. Dieses Minimum gilt für den Test über alle Ordnungen mit denselben ausgewählten Uhren in beiden Stämmen.')
p('Unter 1 296 Mustern mit ganzzahligen Faktoren von 1 bis 6 auf diesen vier Uhren maximiert die erste Zeile den kleineren der beiden relativen Abstände.',9.65,muted)
end('Nachweis    vier.py    /    Interaktiver Versuch    X6_SCALE_I1_Randdynamik.html')
start(6,'Gegenproben und Grenzen','Was die Wirkung offenlässt')
head('Eine Störungsmeldung mit einem Bit')
p('Ein zusätzlicher klassischer Zeiger kann am gemeinsamen Ort beide frühen Antworten vergleichen. Er zeigt null bei der ursprünglichen Fortsetzung und eins bei einer Abweichung. Die Schwelle wird mit der I1.6-Vorhersage kalibriert. Die Zeigerskala verwendet 10⁻²³ und 10⁻¹⁸ für die zwei Antworten.')
p('Für Anfangswerte |Q| ≤ 1/8 und |P| ≤ 10⁻⁵² bleibt die stationäre Lösungsmenge nach Projektion unverändert. Eine Intervallrechnung schliesst zusätzliche Lösungen in der Übergangszone aus. Das Bit erkennt die Klasse, ohne beide reellen Werte einzeln zu messen. Die geforderte Präzision ist keine experimentell belegte Leistung.')
head('Ein Gegenversuch zur globalen Auswahl')
p('Bei identischen Endkopplungen ändert sich die dimensionslose Wirkung um g (1 − C) − w C u² / 2. Hier ist g der Geometriefaktor. Bei gleicher Eingabe in N26 können zwei stationäre Familien ihre jeweiligen Enden symmetrisch teilen. Die früheren Werte sind verschieden.')
tab(['Familie','Eltern jedes Endes','C'],[['Paarregel I1.6','11, 13, 23, 24','−4'],['Alternative Grundform','23, 24','50']],[39,45,16])
p('Gibt man beiden Familien gleiches Gewicht je zulässiger Einheit von u und normiert gemeinsam, erhält die Grundform etwas mehr als die Hälfte. Eine solche Auswahl ist möglich, obwohl sie die Referenz nicht schützt. Diese Häufigkeit ist ein konstruiertes Beispiel.')
head('Reproduzierbarkeit')
p('168 Eingaben, je ein Einzelabschluss und fünf Teilungen, ergeben 1 008 Abschlüsse. Die 34 272 rational verglichenen Gleichungsreste bleiben unverändert. Die Referenzpolynome besitzen kleine Restfehler. Der exakte Satz beruht auf der algebraischen Identität und der Eindeutigkeit der Einzelregel.')
box('Nächste offene Frage','Entsteht an der X6-Grenze von selbst genau ein veränderliches Eingangssignal? Eine zweite unabhängige Antwort würde die hier untersuchte mechanische Erklärung widerlegen.',True)
p('Quellen im Archiv    S1 und I1.10 über rand.md · Zeiger in leser/leser.md · Gegenversuch in mass/endmass.md · Grundlagen der Mechanik nach D. Tong, Classical Dynamics, Kapitel 4.',8.95,muted)
end('Offline-Prüfung    python3 -IBS verify.py    /    Python 3.12    /    SHA-256 im Archiv')
f.save()
