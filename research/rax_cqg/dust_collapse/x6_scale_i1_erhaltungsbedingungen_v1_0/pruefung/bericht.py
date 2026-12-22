# SPDX-License-Identifier: Apache-2.0
"""Druckfassung der Untersuchung I1.9. Nur zum Neusatz ausserhalb des Prüfordners."""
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
f=canvas.Canvas('X6_SCALE_I1_Erhaltungsbedingungen.pdf',pagesize=A4,invariant=1)
f.setTitle('X6-SCALE I1.9 | Minimale notwendige Erhaltungsbedingungen')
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
    tx(W-M,33,'I1.9     ·     22. Dezember 2026',9,muted,'D','r')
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

start(1,'Ergebnis','Welche zwei Werte legen beide Enden fest?')
box('Die Uhr bei 3 und das Gewicht bei 19 genügen gemeinsam.','Bleiben diese beiden Werte bei gleicher Präparation exakt erhalten, erzwingen die stationären Gleichungen die vollständigen Elternmengen beider Ausgänge. Ein einzelner Zeit- oder Gewichtswert reicht im Allgemeinen nicht aus.')
p('In I1.8 blieben sämtliche inneren Zeiten und Gewichte fest. Hier dürfen die übrigen freien Felder neu bestimmt werden. Das bisherige Endgewicht verteilt sich hälftig auf zwei unvergleichbare Ausgänge A und B. Ihre Uhren dürfen verschieden sein.')
head('Was die zwei Bindungen erzwingen')
for j,(label,basis) in enumerate([('N25','23'),('N26','11, 13, 23, 24')]):
    x=M+(V/2+6)*j
    rect(x,y,V/2-6,117,light,8)
    tx(x+14,y+20,label+'   /   Direkte Eltern',10,green,'B')
    for k in range(2):
        a=y+31+39*k
        rect(x+13,a,151,31,white,4)
        tx(x+88,a+20,basis,11,blue,'B','c')
        tx(x+178,a+20,'→',12,blue,'B','c')
        rect(x+194,a,32,31,green,5)
        tx(x+210,a+20,'AB'[k],11,white,'B','c')
y+=129
p('N25 und N26 bezeichnen die Grösse vor der Teilung. In N25 bleibt 13 ausserhalb beider Endvergangenheiten. In N26 hat 13 eine direkte Verbindung zu beiden Enden.')
p('Die Prüfung umfasst alle 221’694 Paare von Vorgängermengen in den beiden Stämmen. Je Stamm ist genau ein Paar möglich. Der Mittelwert der beiden Endzeiten stimmt mit der bisherigen Endzeit überein. Die Differenz bleibt innerhalb der Zeitordnung frei.')
box('Die Fehlertoleranz entscheidet mit.','Beim bisherigen Grenzwert pro Gleichung können trotz beider Bindungen die zwei Verbindungen von 13 fehlen. Eine zusätzliche Kontrolle der Differenz zwischen den Reaktionen bei 17 und 20 erkennt diese Fälle. Die vorliegende Rechnung weist dafür hinreichende Schranken nach.',True)
head('Geltungsbereich')
p('Die Minimalität betrifft einzelne Zeit- und Gewichtswerte im Modell mit hälftiger Teilung. Die Eingaben und die Kalibrierung von I1.6 bleiben vorausgesetzt. Offen bleibt, warum gerade diese zwei Werte im physikalischen Wachstum erhalten sein sollten.')
end('Vollständiger Nachweis im Prüfpaket in kegel.md und einzel.md.   ·   Grundlage I1.8, GitHub #605.')

start(2,'Untere Schranke','Weshalb kein Einzelwert genügt')
p('Wir beginnen mit der Ordnung N26 im Modus L bei D = 1941, a = 0 und W = 2049. Die ursprünglichen direkten Eltern sind 11, 13, 23 und 24. Wählt man für A und B jeweils dieselben vier Eltern, bleibt die gesamte frühere Lösung erhalten.')
head('Ein Gegenbeispiel für jede einzelne Wahl')
p('Nun wählen wir einen einzigen Stammwert, den eine geänderte Lösung exakt übernehmen muss. Für jede Wahl gibt es eine Lösung, in der keine der beiden direkten Verbindungen von 13 besteht. Die Lösung darf je nach festgehaltenem Wert wechseln.')
tab(['Einzeln gehaltener Wert','Eltern von A','Eltern von B'],[
    ['Alle ausser Gewicht 14','12, 23, 24','14, 23, 24'],
    ['Nur Gewicht 14','23, 24','4, 5, 6, 15']],[43,28,29])
p('Im ersten Fall wirkt 13 über 14 auf B. Eine indirekte Verbindung ist keine direkte Elternschaft. Im zweiten Fall fehlt auch jeder indirekte Weg von 13 zu den Enden.')
head('Was die 21 Existenzbeweise abdecken')
p('Vor dem Einsetzen der zwei Ausgänge verbleiben 25 Ereignisse. Zu jedem gehören eine Zeit und ein Gewicht. Die Rechnerprüfung deckt 44 innere und 6 offene Einzelwerte ab. Ein Teil ist bereits fest vorgegeben. Andere Uhren ergeben sich gemeinsam aus der Uhr bei 3 und der Wahl des Lösungszweigs.')
p('Für die freien Werte schliesst die Rechnung jeweils den unbekannten exakten Referenzwert in ein sehr kleines Intervall ein. Für jeden Punkt dieses Intervalls wird die Existenz einer passenden Lösung mit anderen Eltern bewiesen. So ist die Gleichheit mit der Referenz gesichert.')
box('Was daraus folgt','Auch wer nach Kenntnis der Präparation auswählen darf, welchen Einzelwert er bewahrt, kann im Stamm N26 die direkte Elternschaft von 13 damit allein nicht garantieren. Zwei einzelne Werte sind daher als allgemeine Mindestzahl notwendig.')
box('Eine engere Frage bleibt offen','Beim Sonderfall Gewicht 14 verletzt das verwendete Gegenbeispiel die beiden zusätzlichen Prognosegrenzen von I1.6. Die Minimalitätsaussage setzt diese Zusatzgrenzen nicht voraus.',True)
end('Existenzbeweise in einzel.py und einzel.md.   ·   Grunddaten unverändert aus I1.6.')

start(3,'Obere Schranke','Wie die zwei Werte die Auswahl einschränken')
p('Wir halten die Uhr bei 3 und das Gewicht bei 19 gemeinsam auf den Werten der exakten Referenz. Für jeden Ausgang darf die gesamte Menge der Vorgänger frei gewählt werden. Wenn ein Ereignis dazugehört, gehört auch seine vollständige Vergangenheit dazu.')
tab(['Stamm','Mengen','Paare','Nach Prüfung der Kinder','Möglich'],[
    ['N25','452','102’378','7’983','1'],['N26','488','119’316','8’955','1']],[15,16,18,34,17],9,'lrrrr')
p('Gleiche Mengen dürfen zweimal auftreten. Vertauschen von A und B zählt als dieselbe Wahl. Die Zahlen sind Anzahlen möglicher Ordnungen und keine Wahrscheinlichkeiten.')
head('1   Die Uhr bei 3 begrenzt die übrigen Uhren')
p('Die Zeitgleichungen lassen an 18 und 21 je zwei Wurzeln offen. Für alle vier Kombinationen werden die möglichen Zeiten durch Intervalle eingeschlossen. Jedes gemeinsame Kind muss in mindestens einer Endvergangenheit liegen. Sonst bleibt bei 23 oder 24 ein Reaktionsbeitrag ohne Ausgleich.')
head('2   Das Gewicht bei 19 liefert die zweite Bindung')
p('Für jede Wurzelwahl lassen sich die Reaktionsdifferenzen als lineares System mit eingeschlossenen Koeffizienten schreiben. Die unbekannten Stammänderungen werden daraus eliminiert. Es verbleiben drei Bedingungen für die beiden Endzeiten. Die freien Randdaten an 8, 9 und 10 sind in der Rechnung enthalten.')
head('3   Sieben Grenzfälle brauchen eine zweite Rechnung')
p('Ein erster Test lässt neben der Referenz vier Paare in N25 und drei in N26 offen. Für jedes Paar könnte das Gleichungssystem nur aufgehen, wenn eine Hilfsvariable null wäre. Die direkte Intervallrechnung schliesst null bei allen sieben aus. Sie erfasst die gesamten Parameterbereiche der drei Modi L, B und U.')
box('Die verbleibende Freiheit','Bei exakter Bindung und exakten Gleichungen stimmen auch alle Stammfelder mit der Referenz überein. Haben die Ausgänge dieselben Eltern und gleiches Gewicht, wirkt nur der Mittelwert ihrer Uhren. Gegenläufige Zeitänderungen sind möglich, solange jede Uhr nach allen ihren Vorgängern liegt.')
end('Intervallrechnung in kegel.py.   ·   Alle sieben Intervalle sind in Lauf.txt einzeln nachgewiesen.')

start(4,'Gegenprobe','Zwei kleine Fehler können die Wahl verändern')
p('Die frühere Prüfung erlaubte pro Gleichung einen Restbetrag von höchstens 7 · 10⁻²¹. Ein Rest ist der berechnete Wert minus der geforderte Wert. Wir verwenden wieder N26 bei D = 1941, a = 0, W = 2049 und halten die Uhr bei 3 sowie das Gewicht bei 19 exakt fest.')
box('Beide Verbindungen können fehlen','A erhält die Eltern 12, 23 und 24. B erhält 14, 23 und 24. Alle vorgeschriebenen Gleichungen ausser den Reaktionen bei 17 und 20 sind exakt erfüllt. Der Betrag beider Reste liegt unter 9,149 · 10⁻²⁵ und damit weit unter der bisherigen Einzelgrenze.',True)
head('Was die Einzelprüfung übersieht')
eq('R₁₇ = −R₂₀    und    0 < R₁₇ < 9,149 · 10⁻²⁵')
p('Die beiden Beiträge heben sich in der Summe auf. Ihre Differenz verdoppelt den Betrag. Das ist relevant, weil sich die Kopplungen von 17 und 20 nach 18 nur um ε = 10⁻¹¹ unterscheiden. Teilt man die Restdifferenz durch diese Zahl, wird der Widerspruch sichtbar.')
tab(['Direkte Eltern A','Direkte Eltern B','Lage von 13','|R₁₇| knapp unter'],[
    ['12, 23, 24','14, 23, 24','indirekt in B','9,149 · 10⁻²⁵'],
    ['12, 13, 23, 24','14, 23, 24','direkt in A','1,781 · 10⁻²⁴'],
    ['23, 24','11, 23, 24','ganz abwesend','5,460 · 10⁻²⁴']],[24,23,25,28])
p('Die drei Gegenbeispiele wurden je zweimal bewiesen. Einmal gelten die exakten Referenzwerte für die zwei Bindungen, einmal die tatsächlich ausgegebenen Polynomwerte. Alle sechs Fälle erfüllen auch die alten Prognosegrenzen für die Gewichte bei 16 und 19.')
head('Warum die Entscheidung kippt')
p('Im ersten Beispiel ist die normierte Differenz grösser als 1,829 · 10⁻¹³. Das ist über 26 Millionen Mal so viel wie die neue Prüfgrenze. Bei exakter Stationarität wäre diese Differenz null. Die Beispiele zeigen daher eine Schwäche des numerischen Prüfkriteriums.')
end('Sechs Existenzbeweise und enge Intervalle für die beiden Endzeiten in paarrest.md und paarrest.py.')

start(5,'Numerische Absicherung','Wie sich der Fehler zuverlässig erkennen lässt')
p('Für die numerische Fassung verwenden wir die folgenden Bedingungen gemeinsam. Alle bisherigen Eingaben, Quellen, Ordnungs- und Positivitätsbedingungen bleiben bestehen. Die beiden Endgewichte betragen je 2⁻²¹.')
tab(['Zu prüfende Grösse','Hinreichende Grenze'],[
    ['Abweichung der Uhr bei 3 von der exakten Referenz','höchstens 10⁻²²'],
    ['Abweichung des Gewichts bei 19 von der exakten Referenz','höchstens 10⁻¹⁷'],
    ['Betrag jedes vorgeschriebenen Gleichungsrests','höchstens 7 · 10⁻²¹'],
    ['Betrag der Restdifferenz bei 20 und 17, geteilt durch ε','höchstens 7 · 10⁻²¹'],
    ['Gewicht jedes gemeinsamen Kindes (23, in N26 auch 24)','mindestens 10⁻²⁰']],[69,31])
eq('|R₂₀ − R₁₇| ≤ 7 · 10⁻³²')
p('Für die Differenz ist eine Auswertung mit exakten Brüchen oder ausreichend enger Intervallrechnung nötig. Direktes Subtrahieren zweier gerundeter Ergebnisse kann die entscheidenden Stellen verlieren. Die angegebenen Grenzen sind hinreichend. Ob sie weiter gelockert werden können, ist offen.')
head('Besteht der ursprüngliche Vorwärtslauf diese Prüfung?')
p('Ja. Die unveränderten Polynome von I1.6 wurden in allen sechs Kombinationen von Schalter und Modus geprüft. Die folgenden Obergrenzen gelten im gesamten jeweiligen Parameterbereich.')
tab(['Grösse','Fehler kleiner als'],[
    ['Uhr bei 3','1,71 · 10⁻²⁴'],['Gewicht bei 19','4,6 · 10⁻²⁵'],['Normierte Restdifferenz bei 20 und 17','5 · 10⁻³¹']],[68,32])
box('Mit den verfügbaren Zahlen arbeiten','Gegenüber den I1.6-Polynomwerten genügen 9 · 10⁻²³ für die Uhr bei 3 und 9 · 10⁻¹⁸ für das Gewicht bei 19. Mit den weiteren Prüfungen sind die Eltern beider Enden eindeutig. Ihr Zeitmittel weicht um weniger als 5 · 10⁻¹¹ von der exakten alten Endzeit ab.')
end('Berechnung ohne Neukalibrierung in vorlauf.py.   ·   Die beiden oberen Zeilen betreffen Feldfehler.')

start(6,'Einordnung und Reproduktion','Was die Minimalität bedeutet')
p('Die Antwort hängt davon ab, welche Abschlüsse man zulässt und was man festhalten darf. Drei unterschiedliche Fragen liefern deshalb unterschiedliche Mindestzahlen.')
head('Eine gemeinsame Uhr in der Familie D')
p('Unter den sieben vorgegebenen Varianten von I1.7 bleibt ein Ende unverändert. Bei exakter Stationarität genügt dort schon ein einziges Gewicht. Bei 19 trennt beispielsweise eine Abweichungsgrenze von 10⁻¹² gegenüber der Vorhersage die Referenz von jeder zulässigen Änderung. Bei zwei unabhängigen Endzeiten gilt dieser Einzelnachweis nicht mehr.')
head('Zwei freie Uhren und alle Elternmengen')
p('Für diese umfassendere Prüfung sind zwei einzelne Stammwerte notwendig und hinreichend. Die Uhr bei 3 und das Gewicht bei 19 sind ein geeignetes Paar. Wir haben keine Einzigkeit dieser Wahl bewiesen. Die Zahl zwei ist keine Untergrenze für beliebige neu definierte Messgrössen.')
head('Eine Alternative bei ungleicher Gewichtsteilung')
p('Bei beliebigen positiven Anteilen gibt es einen anderen hinreichenden Test. Er verwendet drei Reaktionssummen des Stamms und zwei unabhängige Zeitabstände. In N25 sind die Orte 6, 21 und 23 massgeblich. In N26 sind es 13, 11 und 21. Dieser Test bestimmt die Beteiligung von 13. Er setzt Daten des gesamten Stamms voraus.')
box('Offene Frage für I1.10','Lässt sich die Erhaltung der Uhr bei 3 und des Gewichts bei 19 aus den bereits verfügbaren lokalen Gleichungen ableiten? I1.9 zeigt, was bei Erhaltung folgt. Die physikalische Ursache dieser Bindung ist noch offen.')
head('So lässt sich die Rechnung wiederholen')
p('Das vollständige ZIP entpacken und im Ordner X6_SCALE_I1_Erhaltungsbedingungen mit Python 3.12 ausführen. Der Prüfer benötigt nur die Standardbibliothek.')
eq('python3 -IBS verify.py')
p('Die Nachweise und Gegenproben liegen im Paket. Die interaktive Ansicht erlaubt den Wechsel zwischen den Prüfbedingungen. Eine unabhängige externe Replikation steht aus.',9.5,muted)
end('Zusatznachweise in dprobe.md und lokal.md.   ·   Interne Rechnung im Modell der offenen Variante A.')
f.save()
