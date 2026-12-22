# SPDX-License-Identifier: Apache-2.0
"""Druckfassung der Untersuchung I1.10. Nur zum Neusatz ausserhalb des Prüfordners."""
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
f=canvas.Canvas('X6_SCALE_I1_Kausale_Erhaltung.pdf',pagesize=A4,invariant=1)
f.setTitle('X6-SCALE I1.10 | Kausale Erhaltung der Uhr bei 3 und des Gewichts bei 19')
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
    tx(W-M,33,'I1.10     ·     22. Dezember 2026',9,muted,'D','r')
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

start(1,'Ergebnis','Warum bleiben Uhr 3 und Gewicht 19 erhalten?')
box('Die Erhaltung lässt sich unter einer kausalen Bedingung herleiten.',
    'Die Entscheidung über die Teilung fällt erst nach den beiden frühen Aufzeichnungen. Jede Wahl lässt eine Fortsetzung zu, ohne dass man vorherige Verläufe nachträglich aussortiert. Dann müssen die Uhr bei 3 und das Gewicht bei 19 ihre ursprünglichen Werte behalten.')
p('Ein Ausgang wird durch zwei Ausgänge A und B mit je halbem Gewicht ersetzt. I1.9 zeigte, dass zwei erhaltene Werte die direkten Vorgänger beider Ausgänge festlegen. Hier prüfen wir, wie die Erhaltung aus dem Ablauf des Versuchs folgen kann.')
head('Ein Versuch mit zwei möglichen Abschlüssen')
schritt('1','Frühe Aufzeichnung','Die Ereignisse 3 und 19 berechnen je eine Antwort aus ihrer eigenen Vergangenheit und ihrem eigenen Zustand. Sie müssen keine Daten miteinander austauschen.')
schritt('2','Späte Wahl','Erst jetzt fällt die Wahl zwischen dem bisherigen Einzelausgang und der Teilung. Die Entscheidung darf den früheren Aufzeichnungen keine andere Häufigkeit geben.')
schritt('3','Folge für beide Ausgänge','Für den ungeteilten Fall gilt die feste I1.6-Regel. Ihre eindeutige Lösung bestimmt beide Antworten. Bei der Teilung müssen dieselben Antworten vorliegen. Damit sind auch die beiden Feldwerte festgelegt.')
tab(['Stamm vor Teilung','Direkte Eltern von A und von B','Beteiligung von 13'],
    [('N25','23','Kein Weg zu A oder B'),('N26','11, 13, 23, 24','Direkt zu A und B')],[25,43,32])
box('Die stationären Gleichungen allein genügen nicht.',
    'Ohne die Bedingung an das Wachstum gibt es bei identischer früher Präparation andere exakte Lösungen. Sie unterscheiden sich bereits an den beiden frühen Werten. Die physikalische Herkunft der ursprünglichen Kalibrierung bleibt offen.',True)
p('Geltungsbereich sind die offene Variante A und die sechs Parameterbereiche von I1.6. Die Aussagen über exakte Lösungen und die Prüfgrenzen für Näherungen werden getrennt behandelt.',9.7,muted)
end('Kausaler Schluss in kausal.md    ·    Referenz I1.9 aus GitHub #606')

start(2,'Gegenbeweis','Eine einzige Verbindung macht den Unterschied')
p('Wir wählen den Stamm N26 im Modus L mit D = 1941, a = 0, s = +1 und W = 2049. Alle drei Lösungen haben dieselben festen Eingaben. Auch das Gewicht bei 16 ist exakt dasselbe. Die beiden Ausgänge haben je das Gewicht 2⁻²¹.')
head('Was die Ereignisse vorfinden')
p('Die strikte Vergangenheit von 3 enthält 0, 1 und 2. Bei 19 kommen 15 und 16 hinzu. Die Zeiten und Gewichte all dieser Vorgänger, die eingehenden Kopplungen und die vorgesehenen Reaktionssummen sind gleich. 3 und 19 sind untereinander unvergleichbar.')
tab(['Lösung','Direkte Eltern von A','Direkte Eltern von B','13 erreicht A'],
    [('Referenz','11, 13, 23, 24','11, 13, 23, 24','direkt'),('V0','12, 23, 24','14, 23, 24','gar nicht'),('V1','12, 13, 23, 24','14, 23, 24','direkt')],[19,29,29,23])
p('Von V0 zu V1 kommt in der Ordnung genau eine Relation hinzu. Sie führt von 13 zu A. Die übrigen freien Felder dürfen sich auf die neue Ordnung einstellen. In beiden Varianten erreicht 13 den Ausgang B nur indirekt über 14.')
head('Wie weit die frühen Werte abweichen')
tab(['Gegenüber der Referenz','Änderung der Uhr bei 3','Änderung des Gewichts bei 19'],
    [('V0','−3,192195 · 10⁻¹¹','−1,589412 · 10⁻¹²'),('V1','−6,226719 · 10⁻¹¹','−3,100318 · 10⁻¹²')],[32,32,36])
p('Die Tabelle rundet die nachgewiesenen Differenzen. Die beiden Veränderungen sind deutlich grösser als die Toleranzen von I1.9. Zugleich erfüllen beide Lösungen die älteren Prognosegrenzen für die Gewichte bei 16 und 19.')
box('Die Mehrdeutigkeit ist exakt.',
    'Alle vorgeschriebenen Gleichungen sind erfüllt. Die Gegenbeispiele funktionieren auch mit dem gespeicherten I1.6-Polynomwert für das Gewicht bei 16. Insgesamt wurden vier Lösungen durch rationale Einschliessungen nachgewiesen.',True)
p('Der Vergleich betrifft vollständige stationäre Lösungen. Aus ihm lässt sich kein rückwärts gerichteter Signaltransport ableiten.',9.8,muted)
end('Exakte Intervalle und vollständige Elternmengen in zeugen.md und zeugen.py')

start(3,'Lokale Auswertung','Zwei Antworten aus derselben Wirkung')
p('Die neue Prüfung benutzt nur Kopplungen im jeweiligen Anfangsstück. Sie verändert die Uhren 1 und 2 in einer Rechenkopie um 3u und 4u. Alle anderen Felder bleiben fest. Die Verschiebung ist eine mathematische Variation. Sie setzt keine verstellbaren physikalischen Uhren voraus.')
head('Welche Beiträge werden ausgewertet?')
p('Der Staubterm eines Ereignisses j ist −wⱼ Fⱼ / 2. Hier bezeichnet Fⱼ die Zahl 19 plus die Summe der mit den Kopplungen gewichteten quadrierten Zeitabstände zu seinen Vorgängern. Wir ziehen den gemeinsamen Anfang aus 0, 1 und 2 ab.')
tab(['Ort','Frühe Kette mit dem Ort selbst','Für die Wirkung A verwendete Orte'],
    [('3','0, 1, 2, 3','3'),('19','0, 1, 2, 15, 16, 19','15, 16 und 19')],[13,39,48])
p('Mit h = 1/32 wird die erste Antwort aus zwei Stellungen gebildet. Die zweite Antwort vergleicht ausserdem mit der unverschobenen Stellung.')
eq('R₃ = A₃(h) − A₃(−h)       ·       R₁₉ = A₁₉(h) + A₁₉(−h) − 2 A₁₉(0)')
head('Warum gerade das Verhältnis 3 zu 4?')
p('Bei 15 ist das Gewicht null. Bei 16 ergeben die Kopplungen 16 und −9 den Faktor 16 · 3² − 9 · 4² = 0. Das unbekannte Gewicht bei 16 fällt damit aus der zweiten Antwort heraus. Bei 19 ergibt sich dagegen −8 · 3² + 16 · 4² = 184.')
p('Bei 3 sind die Kopplungen −9 und 1. Zusammen mit dem festen Gewicht 1/8 ergibt dies für die lineare Änderung den Faktor −23h/4. Der gewählte Schritt macht den Betrag beider Faktoren gleich.')
eq('ΔR₃ = −(23/128) Δt₃             ΔR₁₉ = −(23/128) Δw₁₉')
box('Die Umrechnung ist exakt und umkehrbar.',
    'Erfasst eine Antwort eine Änderung, ist die entsprechende Feldänderung eindeutig bestimmt. Diese Auswertung erzeugt keinen Anfangswert. Erst die zeitliche Ordnung des Versuchs erklärt, warum die Antworten erhalten bleiben müssen.')
end('Wirkung nach X6-SCALE S1    ·    Symbolische Prüfung mit sechs freien Variablen in antwort.py')

start(4,'Kausaler Schluss','Was folgt aus der Reihenfolge der Wahl?')
p('Wir halten alle Eingaben fest und betrachten ein frühes Protokoll x. Die beiden Antworten darin heissen zusammen R. Die Aufzeichnungen dürfen bei der Fortsetzung weder umgeschrieben noch nach dem späteren Ergebnis ausgewählt werden.')
head('Warum sich die früheren Häufigkeiten nicht verschieben')
p('Sei μ das ursprüngliche Gesetz der frühen Protokolle. Für jede spätere Wahl E und jeden auftretenden Anfang x summieren sich die Wahrscheinlichkeiten der zulässigen Fortsetzungen zu eins. Diese Summe bezeichnen wir mit K(E, x). Für jede Menge B von Antwortpaaren gilt daher')
eq('P(R in B bei Wahl E) = ∫ 1{R(x) in B} K(E, x) dμ(x) = μ(R in B)')
p('Im deterministischen Fall braucht jeder auftretende Anfang eine Fortsetzung für jede mögliche Wahl. Wer nachträglich nur gelungene Abschlüsse behält, kann die Verteilung des Anfangs verändern. Dann gilt der Schluss nicht mehr.')
head('Von der Referenz zur Teilung und zurück')
schritt('1','Ein Ausgang','Für die ursprüngliche Ordnung gibt es genau eine zulässige stationäre Lösung. Die beiden Antworten liegen also mit Wahrscheinlichkeit eins auf einem festen Paar.')
schritt('2','Zwei Ausgänge','Dasselbe gilt nach der späten Wahl der Teilung. Die Umrechnung auf Seite 3 sichert beide Feldwerte. Über alle 221 694 Paare von Vorgängermengen lässt I1.9 pro Stamm genau ein Paar zu.')
schritt('3','Umkehrung','Bei denselben direkten Eltern lassen sich A und B wieder zu einem Ausgang mit gemittelter Uhr zusammenfassen. Die Gleichungen bleiben erfüllt. Die Eindeutigkeit des ursprünglichen Falls liefert die alten Antworten.')
box('Exakte statistische Aussage',
    'Bei exakten Gleichungen entspricht die Wahrscheinlichkeit einer abweichenden Elternwahl genau dem Totalvariationsabstand der beiden Antworten von der festen Referenzverteilung. Das folgt aus der Umkehrung. Für gerundete Anzeigen gilt diese Gleichheit im Allgemeinen nicht.')
end('Beweis und scharfe Grenzen für getrennte Aufzeichnungen in kausal.md, Abschnitte 3 und 4')

start(5,'Grenze der Herleitung','Woher stammen die beiden Ausgangswerte?')
box('Die Regel für einen einzelnen Ausgang ist weiterhin entscheidend.',
    'In N26 sind zwei Regeln für einen Ausgang in allen drei Modi zulässig. In der Grundform sind nur 23 und 24 direkte Eltern. Die Paarregel aus I1.6 ergänzt 11 und 13. Beide Regeln erlauben eine spätere Verdopplung mit gleichen Eltern und halben Gewichten.',True)
head('Die zwei Regeln verlangen verschiedene frühe Werte')
tab(['Paarregel minus Grundform','Untere Grenze','Obere Grenze'],
    [('Uhr bei 3','1,83 · 10⁻¹⁰','1,88 · 10⁻¹⁰'),('Gewicht bei 19','3,5 · 10⁻¹¹','3,8 · 10⁻¹¹')],[46,27,27])
p('Die Grenzen sind strikt und gelten über alle drei vollständigen N26-Parameterbereiche bei jeweils gleichen Eingaben. Dass eine spätere Teilung den Anfang bewahrt, entscheidet deshalb noch nicht, welche Einzelregel gelten soll.')
head('Was in der lokalen Bilanz der Uhr bei 3 fehlt')
p('Ohne die ausgehenden Beiträge ist die berechnete Uhr um mehr als 2,55 · 10⁻⁸ zu klein. Die vier frühen Reaktionsgleichungen können diese unbekannten Beiträge nicht durch eine lineare Kombination beseitigen. Ein vorab berechneter Zuflussausgleich wäre ausreichend, benötigt aber weiterhin eine Berechnungsvorschrift.')
head('Welche zusätzliche Information ist erforderlich?')
tab(['Ziel und erlaubter Fehler','Beim Empfänger bekannt','Zusatzbits'],
    [('Uhr bei 3 bis 10⁻²²','Schalterausgaben, Modus und W','35 oder 42'),('Gewicht bei 19 bis 10⁻¹⁷','Modus, Zweig und Gewicht 16','24 oder 25')],[38,42,20])
p('Die Tabelle vergleicht zwei getrennte Informationsversuche mit festem Nachrichtenformat. Der Sender kennt alle Eingaben. Bei der Uhr fehlen die gesonderten Angaben D und a. Beim Gewicht fehlt jede weitere veränderliche Angabe. Die Bitzahlen dürfen nicht addiert werden.')
p('Die notwendigen Bits hängen von der verfügbaren Information ab. Der bisherige Vorwärtslauf enthält stärkere Vorgaben als diese beiden reduzierten Versuche.',9.8,muted)
end('Parametergrenzen in grund.py    ·    Informationsbedarf und lokale Bilanzen in uhr.md und fluss.md')

start(6,'Reproduktion und Ausblick','Wie wurde die Erhaltung geprüft?')
p('Für den Vorwärtsversuch haben wir die ursprünglichen I1.6-Polynome und Nachrichten unverändert verwendet. Alle frühen Antworten wurden vor der Auswertung der Abschlüsse berechnet.')
tab(['Prüfschritt','Umfang','Ergebnis'],[
    ('Eingaben aus I1.7','168 in sechs Bereichen','Beide Gewichte bestätigt'),
    ('Reihenfolge von 3 zu 15, 16, 19','4 je Eingabe','672 Auswertungen'),
    ('Abschluss des Modells','3 je Eingabe','504 Abschlüsse'),
    ('Vorgeschriebene Gleichungen','17 136 Vergleiche','Identische Reste')],[41,28,31])
p('Zu den drei Abschlüssen gehören der einzelne Ausgang, zwei gleichzeitige Kopien und zwei Enduhren mit den Verschiebungen −1/128 und +1/128. Der allgemeine Nachweis stützt sich auf die Gleichungen und die vollständige Prüfung der Elternpaare in I1.9.')
head('Welche Fehler sind bei einer Rechnung zulässig?')
p('Gegenüber den mit dem Polynom berechneten Antworten genügen Gesamtfehler bis 1,7 · 10⁻²³ bei 3 und 1,79 · 10⁻¹⁸ bei 19. Sämtliche Rundungsfehler sind einzurechnen. Die weiteren Voraussetzungen von I1.9 bleiben bestehen.')
p('Jeder vorgeschriebene Rest hat höchstens den Betrag 7 · 10⁻²¹. Die Differenz der Reaktionsreste bei 17 und 20 darf höchstens 7 · 10⁻³² betragen. Die gemeinsamen Kinder tragen jeweils mindestens 10⁻²⁰. Der Vorwärtsversuch erreicht für die Restdifferenz weniger als 5 · 10⁻⁴².')
head('Offline nachrechnen')
p('Das ZIP vollständig entpacken. Im Ordner X6_SCALE_I1_Kausale_Erhaltung mit Python 3.12 den folgenden Befehl ausführen. Die Rechnung benötigt nur die Standardbibliothek.')
eq('python3 -IBS verify.py')
box('Offene Frage für I1.11',
    'Lässt sich die Paarregel im ungeteilten N26-Modell durch eine unabhängig begründete lokale Bedingung von der ebenfalls zulässigen Grundform unterscheiden? Erst dann wäre geklärt, welche Referenz die Erhaltung schützen soll.')
p('Interner mathematischer Modelltest. Eine externe Replikation und eine physikalische Messvorschrift für die Antworten stehen aus.',9.65,muted)
end('Rechenweg in versuch.py    ·    Nachweise und Prüfprotokolle im vollständigen Archiv')
f.save()
