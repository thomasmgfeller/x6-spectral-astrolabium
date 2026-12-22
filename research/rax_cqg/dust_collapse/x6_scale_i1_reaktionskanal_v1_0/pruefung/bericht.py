# SPDX-License-Identifier: Apache-2.0
"""Druckfassung der Untersuchung I1.12. Nur zum Neusatz ausserhalb des Prüfordners."""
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
f=canvas.Canvas('X6_SCALE_I1_Reaktionskanal.pdf',pagesize=A4,invariant=1)
f.setTitle('X6-SCALE I1.12 | Die Reaktionskanäle der ursprünglichen X6-Randwirkung')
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
    tx(W-M,33,'I1.12     ·     22. Dezember 2026',9,muted,'D','r')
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

start(1,'Ergebnis','Reicht eine einzige Randreaktion?')
box('Die ursprüngliche X6-Wirkung lässt zwei unabhängige Antworten zu.',
    'Im geprüften N26-Modell können beide Enduhren und der Impuls am ersten Ende exakt gleich bleiben, während sich der Impuls am zweiten Ende ändert. Alle 35 geschlossenen Gleichungen bleiben erfüllt.')
p('I1.11 erklärt die Erhaltung von Uhr 3 und Gewicht 19 mit einem Teiler, der nur einen veränderlichen Eingang hat. I1.12 untersucht, ob diese Begrenzung bereits in der offenen Variante A der ursprünglichen Wirkung steckt.')
head('Zwei verschiedene Fragen')
schritt('1','Was bewirkt eine Änderung des Anschlusses?',
    'Bei identischer Vorbereitung ändern sich beide Grössen, wenn das zweite Ende die direkten Eltern 11 und 13 verliert. Die mittlere Endzeit darf sich beim Lösen der Gleichungen ändern.')
schritt('2','Wie viele Signale braucht die Übertragung?',
    'Jetzt bleibt die Ordnung gleich. Wir variieren die Vorbereitung so, dass beide Enduhren feststehen. Bei der geänderten Anbindung lassen sich die beiden Reaktionen unabhängig verändern. Ein einziger stetig veränderlicher Zahlenwert reicht dafür nicht.')
head('Die Kontrollrechnung')
tab(['N26 vor Teilung','Direkte Eltern von A','Direkte Eltern von B','Rang bei festen Uhren'],
    [['D1 · Kontrolle','11, 13, 23, 24','11, 13, 23, 24','1'],
     ['D2 · Gegenprobe','11, 13, 23, 24','23, 24','2']],[23,25,25,27])
p('Beide Enden sind maximal und untereinander unvergleichbar. Sie teilen das alte Gewicht zu gleichen Teilen. Auch die Vereinigung ihrer Vergangenheiten ist dieselbe. Diese beiden Erhaltungsbedingungen reichen folglich nicht aus.')
box('Was den alten Anschluss eindeutig auswählen würde',
    'Eine zusätzliche Forderung an die Antwort des Randes genügt. Bei stationär nachgestellter relativer Uhr und ohne zusätzliche Gerätewirkung reicht sogar eine gezielte Prüfung an vier Stammuhren. Warum die Natur diese Forderung erfüllen sollte, bleibt offen.',True)
end('Lesefolge    2  Schnittwirkung     3  Stationarität     4  Signale     5  Auswahlregel     6  Reproduktion')

start(2,'Herleitung','Welche Arbeit leistet der Rand?')
p('Wir schneiden nur die Enden vom Stamm ab. Weil ein maximales Ereignis nie zwischen zwei Stammereignissen liegt, bleiben dort alle Intervallzahlen gleich. Beim Zusammensetzen der Wirkung fehlen einzig die Paare vom Stamm zu den Enden.')
eq('S∂ = −Σᵢⱼ [g Δaᵢⱼ + ½ wⱼ Δcᵢⱼ (tⱼ − tᵢ)²]')
p('Δ vergleicht die gemeinsam und die getrennt gezählte Ordnung. Der Geometrieterm hat bei fester Ordnung keine Zeitableitung. Die Einzelgewichte sind additiv. Die sechs besonderen Kopplungen betreffen keine Endspalte. Für jedes Ende j ergibt sich daher ein eigener Impuls.')
eq('Πⱼ = −wⱼ Σᵢ cᵢʲ (tⱼ − tᵢ)                 ∂Πⱼ / ∂tᵢ = wⱼ cᵢʲ')
head('Wo der zweite Beitrag steckt')
p('Schreibe die Endzeiten als T + u und T − u. Eine gemeinsame Verschiebung der Uhren prüft die Summe. Eine gegenläufige Verschiebung prüft die Differenz.')
eq('Π(A) dt(A) + Π(B) dt(B) = (Π(A) + Π(B)) dT + (Π(A) − Π(B)) du')
p('Wer nur die gemeinsame Zeit variiert, sieht einen einzigen Koeffizienten. Das ist eine Beschränkung der Auslese. Die Differenz der beiden Reaktionen kann weiterhin Information über den Stamm enthalten. Die offene Wirkung setzt keine der beiden Reaktionen auf null.')
head('Die Endspalten in D2')
tab(['Ende','4','5','6','11','13','19','21','22','23','24','Summe'],
    [['A','0','0','−8','1','1','−8','16','−8','1','1','−4'],
    ['B','16','16','16','0','0','−8','16','−8','1','1','50']],[12]+[7]*10+[18])
p('Für jeden Vorgänger zählt die Zahl der Zwischenereignisse. Bei 0, 1, 2, 3 oder mehr als 3 beträgt der Koeffizient 1, −9, 16, −8 oder 0. Alle ausgelassenen Einträge sind null. Der kleine Ausschnitt an den Uhren 6 und 11 hat Determinante −16. Das belegt zunächst nur zwei virtuelle Richtungen.')
box('Der ursprüngliche Gesamtrand',
    '8, 9 und 10 tragen je eine offene Uhr und ein offenes Gewicht. Hinzu kommt die einzelne Enduhr. Die innere stationäre Reduktion hat an allen sechs Referenzbereichen Rang 7. Bei vollständig festgelegter I1.6-Vorbereitung bleibt lokal keine freie Richtung.')
end('Quellen    X6-Randwirkung vom 15.12.2026, Abschnitt 2    ·    S1, offene Variante A    ·    gesamt/rand.md')

start(3,'Stationäre Gegenprobe','Beide früheren Werte ändern sich')
p('Wir vergleichen für jeden Eingabepunkt D2 mit D1. Alle fünf Angaben m, D, a, s und W sowie die halbe Zeitdifferenz u sind paarweise identisch. A behält alle Eltern. Die Umordnung bei B verändert auch die Schichtgewichte früherer Ereignisse.')
head('Gültigkeitsbereich')
p('N26 vor der Teilung, s = +1, |a| ≤ 1,5 · 10⁻⁹ und |W − 2049| ≤ 0,01. Beide Ausgänge haben Gewicht h = 2⁻²¹. Die Rechnung umfasst jede feste halbe Zeitdifferenz |u| ≤ 1/128, einschliesslich gleicher Endzeiten. Die Mittelzeit T wird für jede Ordnung mitbestimmt.')
tab(['Modus','D-Bereich','Δ Uhr 3  × 10¹²','Δ Gewicht 19  × 10¹²'],
    [['L','1938,81 bis 1948,07','−93,777 bis −91,535','−18,879 bis −18,128'],
    ['B','1901 bis 2050','−94,232 bis −91,930','−18,355 bis −17,665'],
    ['U','1940,9995 bis 1941,002','−92,542 bis −91,921','−18,741 bis −18,312']],[14,30,28,28])
p('Jede Zeile umschliesst D2 minus D1 über den ganzen angegebenen Bereich. Beispielsweise fällt Uhr 3 im Modus L um mindestens 91,535 · 10⁻¹². Das kleinere Gewicht bei 19 ist keine Aussage über einen Verlust physikalischer Ruhemasse.',9.6,muted)
head('Wie die stationären Werte gesichert sind')
schritt('1','Vollständige Gleichungen',
    'Die 13 Bedingungen an die Gewichte und die 22 vorgeschriebenen Reaktionen bleiben wirksam. Gegenüber der gemeinsamen Endzeit kommt an Stammort i der Term h (cᵢ(A) − cᵢ(B)) u hinzu. Die Uhren an den beiden Enden bleiben offen.')
schritt('2','Existenz im ganzen Eingabebereich',
    'Jede Box enthält genau einen Fixpunkt. Die Kontraktionsschranke liegt unter 0,055. Gewichte und Zeitordnung sind zulässig.')
schritt('3','Differenz vor dem Runden',
    'Beide Systeme werden auf denselben Ursprung gebracht. Für quadratische Gleichungen liefert die Ableitung am Mittelpunkt die exakte Sekante. Rationale Intervalle schliessen die verbleibenden Fehler ein.')
box('Grenze der Interpretation',
    'Die Differenz zweier stationärer Lösungen beweist keine Einwirkung eines späteren Ereignisses auf die Vergangenheit. Sie zeigt, dass die offene Wirkung allein die beiden früheren Werte nicht schützt.',True)
end('Nachweis    kanal.md, Abschnitte 1 und 2    ·    kanal.py    ·    Vergleich mit I1.7 und I1.10')

start(4,'Übertragung','Wenn beide Enduhren feststehen')
p('Die Ordnung D2 bleibt jetzt fest. Wir wählen unterschiedliche Vorbereitungen. Weil T mit D streng wächst, lässt sich zu jedem a und W genau ein D im betrachteten Lösungszweig finden, das beide Zeiten T ± u am jeweiligen Referenzwert hält.')
head('Die entscheidende Determinante')
p('Normiere die Impulse durch ℓ = Π/h. Die Ableitung der beiden normierten Impulse nach a und W bei festem T und u hat die Determinante Δ₂. Aus der vollständigen Ableitung folgt')
eq('Δ₂ = det ∂(T, ℓ(A), ℓ(B)) / ∂(D, a, W)  ÷  (∂T / ∂D).')
tab(['Modus','Untergrenze ∂T / ∂D','Abstand D zur Mitte','Δ₂ × 10¹²'],
    [['L','0,0044738','unter 0,00006','197 728 bis 197 767'],
     ['B','0,0002889','unter 0,00091','197 711 bis 197 765'],
     ['U','0,0044589','unter 0,00006','197 400 bis 197 446']],[15,29,28,28])
p('Kein Intervall enthält null. Auch die entlang einer Verbindungsstrecke gemittelten Ableitungen erfüllen die Schranken. Daher gilt der Ausschluss für endliche Änderungen und nicht nur für eine lineare Näherung.')
box('Ein direkter Vergleich',
    'Setzen wir a von 0 auf 1,5 · 10⁻⁹ und wählen W so, dass die Reaktion bei A exakt dieselbe bleibt, dann fällt der Impuls bei B um 3,69 bis 3,71 · 10⁻¹⁷. Bei D1 bleibt die Änderung exakt null. Die HTML-Fassung stellt beide Fälle gegenüber.')
head('Selbst das günstigste einzelne Signal verliert Information')
p('Wir erlauben dem Sender einen beliebigen stetigen reellen Wert. Endzeiten und Hilfsdaten bleiben fest. Am Rand des normierten Eingabequadrats haben zwei gegenüberliegende Punkte zwangsläufig denselben Sendewert. Ihre beiden Impulspaare sind jedoch getrennt. Die Auswertung muss bei mindestens einem Punkt einen Fehler machen.')
eq('7,39 · 10⁻¹⁸ < bestmöglicher maximaler Impulsfehler < 7,41 · 10⁻¹⁸')
p('Die obere Grenze folgt, wenn die Impulsdifferenz übertragen und der verbleibende Wertebereich jeweils halbiert wird. Das setzt Zugriff auf beide Impulse voraus. Die Schranke gilt in dimensionslosen Modellgrössen. Sie beurteilt weder die Messbarkeit noch einen zeitlichen Signalverlauf mit Speicher.',9.65,muted)
end('Nachweis    kanal.md, Abschnitte 3 und 4    ·    Maximum über beide Impulse und die ganze Vergleichsfläche')

start(5,'Bedingter positiver Satz','Was den alten Anschluss auswählt')
p('Rang eins allein sagt noch nicht, welche Vorgänger der Kanal hat. In N26 ist ein doppeltes Ende mit zweimal 23 und 24 als Eltern ebenfalls stationär zulässig und liefert gleichgerichtete Reaktionen. Es weicht von der Einzelregel I1.6 ab.')
head('Weg 1  ·  Die gemeinsame Antwort bleibt erhalten')
p('Beide Enden sollen ansprechen. Bei festen Endzeiten sei die Summe ihrer virtuellen Impulsänderungen auf den Prüfachsen aus I1.11 proportional zur Antwort des Einzelendes Z, mit einem gemeinsamen Faktor ungleich null. Die Einzelantworten dürfen zunächst beliebig sein.')
eq('c(A) + c(B) = κ c(Z)     auf den Prüfachsen     ⇒     A = B = Z')
p('An den gemeinsamen Kindern 23 bzw. 23 und 24 sind nur 0 und 1 möglich. Damit bleibt κ gleich 1 oder 2. Der vollständige Vergleich liefert für 1 stets einen stummen Ausgang. Bei 2 muss jede Komponente mit der alten übereinstimmen, da kein erlaubter Koeffizient der Mittelwert zweier verschiedener erlaubter Werte ist.')
head('Weg 2  ·  Eine zweite Ableitung bleibt erhalten')
p('Bei festem T soll sich nur die relative Uhr stationär nachstellen. Ohne zusätzlichen Geräteterm wird die Krümmung K = −I″ / w des so reduzierten Endbeitrags entlang einer gezielten Änderung der Stammuhren geprüft. Hier ist w = 2⁻²⁰. Uhr 3 und Gewicht 19 werden nicht angeregt.')
eq('v = 6 e₄ + e₁₁ + 2 e₁₈ + 2 e₂₁')
tab(['Stamm','Alle Paare','Sollwert K(v)','Treffer','Kleinster Abstand'],
    [['N25','102 378','−360','1','7/16'],['N26','119 316','65','1','2/25']],[15,20,21,15,29])
p('In jedem Stamm ist das einzige passende Paar (Z, Z). Dann folgt u = 0. Die beiden halben Endbeiträge ergeben zusammen wieder alle Gleichungen der Einzelregel. Ihre Eindeutigkeit sichert Uhr 3 und Gewicht 19.')
box('Beide Wege verlangen eine physikalische Zusatzbedingung.',
    'Der Schnittterm setzt die Teile derselben Geschichte zusammen. Eine andere Verknüpfung ist eine andere Geschichte. Ihre Antwort muss allein deshalb nicht gleich sein. Die hier gewählte Prüfrichtung wurde an N25 und N26 entwickelt.',True)
end('Nachweise    spalten/rang.md    ·    reduktion/reduktion.md    ·    Z bezeichnet die ursprüngliche Vergangenheit')

start(6,'Beleg und Ausblick','Was die Rechnung abdeckt')
head('Vollständige Zählung vor der erneuten Lösung')
p('Jede zulässige Vorgängermenge enthält mit jedem Ort auch dessen Vergangenheit. Aus 452 bzw. 488 solchen Mengen bilden wir ungeordnete Paare mit Wiederholung. Der Rang bezieht sich hier auf die virtuellen Änderungen der in I1.11 gewählten Stammuhren.')
tab(['Stamm','Rang 0','Rang 1','Rang 2','Insgesamt'],
    [['N25','465','14 224','87 689','102 378'],['N26','465','15 340','103 511','119 316']],[18,18,19,21,24])
p('Die Zahlen enthalten geometrisch mögliche Paare. Sie geben keine Häufigkeiten stationärer Universen an. Der Ausschluss auf tatsächlich gelösten Feldern verwendet den gesondert zertifizierten N26-Zweig D2.')
head('Ein unbekanntes Randgerät')
p('Ergänzt man einen glatten lokalen Geräteterm, der nur T und u kennt, kann eine einzelne Prüfung den falschen Anschluss akzeptieren. Bei positiver Gesamtkrümmung in u reichen zwei Richtungen. Die zweite ist e₄ + e₆ + e₁₁ + e₁₃. Bei unbekanntem Vorzeichen bleibt ein fremdes Paar mit zusätzlichem Ort 18 übrig. Dessen erste Ableitung bei 18 ist falsch.')
head('Offline nachrechnen')
schritt('1','Das Prüfarchiv vollständig entpacken.',
    'Im Hauptordner mit Python 3.12 den Befehl python3 -IBS verify.py starten. Der Lauf prüft SHA-256, erzeugt die neuen Protokolle und wiederholt den vollständigen Referenzlauf von I1.11 einschliesslich seiner Vorstufen.')
schritt('2','Die Abschnitte einzeln nachvollziehen.',
    'kanal.md enthält den stationären Nachweis und die beiden Fehlerschranken. Die Unterordner gesamt, spalten und reduktion untersuchen den ursprünglichen Rand, alle Elternpaare und die nachgestellte relative Uhr. Lauf.txt enthält die Zahlen.')
box('I1.13  ·  Nächste offene Frage',
    'Kann eine unabhängig vorgegebene Kopplung an den Aussenraum die gemeinsame Antwort bei einer Teilung erhalten? Dabei müsste auch erklärt werden, warum die relative Uhr stationär wird. Bis dahin bleibt die Auswahlregel bedingt.')
end('Referenz    GitHub #608    ·    Hauptstand bb6692324fb4    ·    Interne Rechnung, externe Replikation offen')
f.save()
