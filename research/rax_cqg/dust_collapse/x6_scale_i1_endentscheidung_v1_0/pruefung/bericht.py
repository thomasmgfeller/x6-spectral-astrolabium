# SPDX-License-Identifier: Apache-2.0
"""Druckfassung der Untersuchung I1.8. Nur zum Neusatz ausserhalb des Prüfordners."""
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
f=canvas.Canvas('X6_SCALE_I1_Endentscheidung.pdf',pagesize=A4,invariant=1)
f.setTitle('X6-SCALE I1.8 | Kausale Herleitung der zusätzlichen Endverknüpfung')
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
    tx(W-M,33,'I1.8     ·     22. Dezember 2026',9,muted,'D','r')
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
def arrow(x,b,z,d,col=muted):
    aa=atan2(d-b,z-x)
    line(x,b,z,d,col,1.1)
    for th in (-.48,.48):line(z,d,z-5*cos(aa+th),d-5*sin(aa+th),col,1.1)

start(1,'Ergebnis','Lässt sich die Verbindung von 13 vorhersagen?')
box('Ja, wenn die inneren Zeiten und Gewichte von I1.6 erhalten bleiben.',
    'Bereits bei Ereignis 15 zeigen die zwei vorhandenen Signale, ob 13 mit beiden Endereignissen verbunden werden muss. Dafür genügen vier Nachkommastellen je Signal. Die Regel braucht keine neue Nachricht und keine Anpassung der Gewichte.')
p('Wir teilen das bisherige Endgewicht zwischen zwei neuen Ausgängen auf. Die Frage lautet, ob aus den Daten vor der Geburt von 16 folgt, welche direkten Eltern diese Ausgänge benötigen. N25 und N26 bezeichnen den jeweiligen Stamm vor der Teilung.')
head('Welche Eltern bleiben möglich?')
for ix,txt in enumerate(['N25   /   Schalter −1','N26   /   Schalter +1']):
    x=M+ix*(V+12)/2
    ww=(V-12)/2
    rect(x,y,ww,133,light,7)
    tx(x+14,y+19,txt,10,green,'B')
    for a in range(2):
        rect(x+13,y+34+36*a,ww-76,26,white,4)
        tx(x+(ww-76)/2+13,y+51+36*a,'23' if not ix else '11, 13, 23, 24',11.4,blue,'B','c')
        arrow(x+ww-60,y+47+36*a,x+ww-42,y+47+36*a)
        rect(x+ww-37,y+34+36*a,24,26,green,5)
        tx(x+ww-25,y+51+36*a,'AB'[a],10,white,'B','c')
    tx(x+13,y+118,'13 ist an keinem Ende beteiligt.' if not ix else '13 gehört zu beiden Elternmengen.',9.1,blue,'D')
y+=145
p('Wir haben sämtliche 221’694 Paare von Vorgängermengen geprüft. Pro Stamm bleibt genau ein Paar übrig. Unter den angegebenen Bedingungen gilt das auch, wenn die beiden Endzeiten verschieden sind und sich die Randdaten an 8, 9 und 10 ändern dürfen.')
box('Wo die Entscheidung offenbleibt',
    'Bei gleicher früher Präparation können mehrere Endverknüpfungen zulässig sein, wenn die übrigen inneren Felder neu bestimmt werden. Sogar beide Gewichtsprognosen können innerhalb der Toleranz liegen. In diesem Fall reicht das frühe Signal allein nicht aus.',True)
head('Was wurde hergeleitet?')
p('Die Endverknüpfung folgt aus der Verträglichkeit mit den bereits gesetzten inneren Feldern. Ihre spätere Ausführung gelingt mit lokalen Meldungen. Die alte Kalibrierung enthält Wissen über das stationäre Modell. Ihre physikalische Entstehung bleibt offen.')
end('Ausgangspunkt     I1.6 aus GitHub #603 und die Zusatzprobe D aus I1.7, GitHub #604.')

start(2,'Kausaler Vorbereich','Zwei Fortsetzungen derselben frühen Daten')
p('Vor der Geburt von 16 sind genau die Ereignisse 0, 1, 2 und 15 seine kausalen Vorgänger. Die Reihenfolge, in der ein Programm Ereignisse berechnet, kann daran nichts ändern. Ereignis 13 liegt auf einem anderen Zweig.')
rect(M,y,V,115,light,7)
for i,x in enumerate([76,137,198,299,422]):
    if i<4:arrow(x+15,y+36,[137,198,299,422][i]-16,y+36)
    f.setFillColor(cc(green if i<4 else blue))
    f.circle(x,H-y-36,13,stroke=0,fill=1)
    tx(x,y+39.5,['0','1','2','15','16'][i],9.8,white,'B','c')
tx(199,y+17,'Schalter',8.3,green,'D','c')
tx(298,y+17,'Auslese',8.3,green,'D','c')
tx(422,y+17,'Gewicht setzen',8.3,blue,'D','c')
arrow(198,y+51,198,y+80)
rect(214,y+67,290,31,white,4)
tx(223,y+87,'3    →    gemeinsame Eltern 4, 5, 6    →    13',10)
line(198,y+80,214,y+80)
tx(59,y+86,'Zweiter Zweig',9,muted,'B')
y+=127
p('Auch nach den Modelluhren liegt 13 später. In der geprüften Familie I1.7 gilt t₁₃ > 4,81242 und t₁₆ < 4,00027. Für die Kausalität ist die fehlende Ordnungsbeziehung entscheidend. Die gesamte Reaktion bei 15 ist fest, ihre Aufteilung auf einzelne spätere Verbindungen ist es nicht.')
head('Gegenbeispiel bei freier Neuberechnung')
p('Im Stamm N26 bleiben die Eltern des ersten Ausgangs 11, 13, 23 und 24. In der folgenden Tabelle ändert sich nur die Elternwahl am zweiten Ausgang. Gezeigt wird das stationäre Gewicht minus I1.6-Prognose in Einheiten von 10⁻⁹.')
tab(['Fall','Eltern am zweiten Ende','Δ bei 16','Δ bei 19','13 dabei?'],
    [['D1','11, 13, 23, 24','≈ 0','≈ 0','Ja'],['D2','23, 24','−0,823045','−0,018527','Nein'],['D4','13, 23, 24','+3,707102','+0,040956','Ja']],[11,34,19,19,17],9.2,'llrrr')
p('Die Grenzen betragen 2,2 und 0,053 in diesen Einheiten. D1 und D2 treffen beide Gewichte im gesamten geprüften Bereich. Sie geben entgegengesetzte Antworten zu 13. Wer nur die frühen Eingaben und die zwei Fehlerschranken kennt, kann keine eindeutige Wahl treffen.')
box('Auch bei ausschliesslich neuen Endverknüpfungen bleibt eine Lücke.',
    'D2 und D4 sind an 75 Rasterpunkten gemeinsam zulässig. Bei jedem davon muss eine gemeinsame Prognose für das Gewicht bei 16 mindestens eines der beiden Ziele verfehlen. Das folgt bereits aus I1.7.',True)
end('Zahlenbeispiel     Modus L, D = 1941, a = 0, W = 2049, s = +1.     Nachweis in vergangenheit.md.')

start(3,'Entscheidung vor der Geburt von 16','Zwei vorhandene Signale genügen')
p('Die Vorwärtsregel aus I1.6 sendet von 2 über 15 die beiden Beträge C₁₆ und C₁₉. Sie entsprechen den vorhergesagten Gewichten, multipliziert mit den bekannten Faktoren der lokalen Gleichungen. Schon bei 15 lassen sich die beiden Beträge gemeinsam auswerten.')
eq('R = 19 C₁₉ − C₁₆')
box('Vergleich mit 0,2059',
    'Unter der Schwelle gilt s = −1, oberhalb gilt s = +1. Die Entscheidung über 13 folgt daraus, wenn die inneren Felder erhalten bleiben. Bei der späteren Geburt der Enden wird die passende Rolle über die Elternstruktur erkannt.')
head('Wie die Zahlen entstehen')
p('Die linearen Koeffizienten beider Signale für die normierte Eingabe D haben in den sechs alten Polynomsätzen Quotienten zwischen 19,6200 und 20,3284. Die grösste ganze Zahl unter allen sechs Quotienten ist 19. Die Differenz mit diesem Faktor verringert den gemeinsamen Einfluss von D.')
p('Nach dem Subtrahieren der Polynome begrenzt die Summe der Beträge ihrer übrigen Koeffizienten den Abstand zum konstanten Term. Die folgenden Schranken gelten vor der Rundung im gesamten jeweiligen Bereich.')
tab(['Modus','Höchstens bei −1','Mindestens bei +1'],
    [['L','0,204884','0,207211'],['B','0,204875','0,206985'],['U','0,204495','0,207340']],[20,40,40],9.7,'lrr')
p('Der gerundete Mittelpunkt der engsten ungerundeten Schranken ergibt 0,2059. Die Zahlen 19 und 0,2059 sind aus der bisherigen Tabelle bestimmt. Sie sind keine neuen physikalischen Konstanten.')
head('Wie viele Dezimalstellen sind nötig?')
p('Vier Nachkommastellen je Betrag verändern R um höchstens 20 × 0,00005 = 0,001. Der Abstand zur Schwelle ist beidseits grösser. Bei drei Stellen fallen zwei Eingaben in Modus B mit a = 0 und W = 2049 zusammen. D = 1901 bei −1 und D = 1957 bei +1 liefern beide das Paar (0,040 und 0,013).')
p('Damit sind vier Stellen bei gleicher Dezimalrundung ohne Nebenwissen minimal. Die Grenze betrifft die Schalterentscheidung. Die tatsächlichen Gewichte werden weiterhin mit den ungerundeten Signalen gesetzt.',9.8,muted)
end('Herleitung und Prüfung     bindung.md, bindung.py und Entscheidungen.json.')

start(4,'Eindeutigkeit','Warum die gemeinsamen Eltern feststehen')
p('Wir entfernen das alte Ende und erlauben zwei neue, untereinander unvergleichbare maximale Ereignisse. An beiden darf die gesamte Vorgeschichte frei gewählt werden. Wer ein Ereignis als Vorgänger hat, muss auch dessen Vergangenheit enthalten. Eine so abgeschlossene Menge heisst Ordnungsideal.')
tab(['Stamm','Ideale','Paare mit Wiederholung','Zulässige Paare'],
    [['N25','452','102’378','1'],['N26','488','119’316','1'],['Zusammen','940','221’694','2']],[21,16,37,26],9.5,'lrrr')
p('Gezählt wird jeder Stamm für sich. Bei M Idealen gibt es M(M+1)/2 Paare einschliesslich zweier gleicher Ideale. Der Tausch der beiden Enden zählt einmal. Die Gewichtsanteile und Zeiten werden durch Ungleichungen erfasst. Sie werden nicht als einzelne Rasterpunkte gezählt.')
head('1   Die gemeinsamen Kinder müssen beide Enden erreichen')
p('Die gemeinsamen Kinder sind 23 in N25 und 23, 24 in N26. Fehlt eines an beiden Enden, fällt sein alter positiver Endbeitrag weg. Bei nur teilweisem Anschluss widersprechen sich im Regelfall die Bilanzen des Kindes und von 21. Es bleiben 648 Sonderfälle in N26. Davon scheitern 552 an der Reaktion bei 6, weitere 80 bei 4 und die letzten 16 an einer Kombination von 11, 16 und 17.')
head('2   Die Schichtwerte begrenzen weitere Vorgänger')
p('Sind alle Kinder an beiden Enden beteiligt, legt ihre Bilanz die gewichtete mittlere Endzeit bis auf die erlaubte Abweichung fest. Je Stamm bleiben zunächst 18 Ideale. Bei 4 und 6 liegen die alten Kopplungen in den entscheidenden Schritten jeweils an einem Rand der möglichen Werte. Abweichungen beider Enden können sich deshalb nicht aufheben.')
head('3   Die freien Ausgänge können die Differenz nicht ausgleichen')
p('In den Zeilengruppen (11, 16, 17) und (18, 19, 22) tragen die offenen Ausgänge 8, 9 und 10 jeweils mit denselben Koeffizienten bei. Durch Subtraktion einer linearen Interpolation fällt ihr Einfluss exakt weg. So scheiden der Ersatz von 13 durch 12 und ein zusätzlicher Anschluss von 18 aus.')
box('Ergebnis der Rückrechnung',
    'Übrig bleiben an beiden Enden genau die ursprünglichen Eltern. Die Rechnung benötigt weder gleiche Endzeiten noch eine vorab festgelegte Elternmenge für den ersten Ausgang. Sie setzt die inneren Felder von I1.6 voraus.')
end('Vollständiger Beweis mit rationalen Intervallen     starre.md und starre.py.')

start(5,'Reichweite des Beweises','Wie gross muss eine Änderung sein?')
p('A und B erhalten positive Anteile λ und μ mit λ + μ = 1 am alten Endgewicht w* = 2⁻²⁰. Wir nennen den kleineren Anteil p. Die Zeiten beider Enden dürfen unabhängig variieren, solange sie später als ihre jeweiligen Vorgänger liegen.')
head('Einheitliche Untergrenze')
p('Jᵢ bezeichnet die Reaktion am inneren Ereignis i. Ändert sich auch nur eine der beiden Vorgängermengen gegenüber der Referenz, folgt für mindestens eine vorgeschriebene Reaktionszeile')
eq('maxᵢ |Jᵢ neu − Jᵢ alt|  >  w* · p / 50')
p('Bei exakt erfüllten Gleichungen und festen inneren Feldern der exakten Referenz ist jede echte Änderung damit für beliebige positive Anteile ausgeschlossen. Die Aussage gilt über alle drei Parameterbereiche und beide Schalterstellungen.')
head('Was die Rechentoleranz erlaubt')
p('Für den Vorwärtslauf von I1.6 hat jede alte Zeile einen Restbetrag unter 7 · 10⁻²¹. Dieselbe Grenze gilt für die neue Lösung. Die Summe beider Grenzen ist kleiner als der erzwungene Abstand, sobald p mindestens 7,340032 · 10⁻¹³ beträgt.')
box('Hälftige Teilung in I1.7',
    'Mit p = 1/2 muss bei jeder geänderten Elternwahl ein neuer Reaktionsrest grösser als 9,5367 · 10⁻⁹ sein. Dieses Resultat betrifft die Gleichungen. Der Fehler eines einzelnen Gewichts ist eine eigene Messgrösse.')
head('Gegenprobe mit sehr kleinem Anteil')
p('Im Stamm N26 lassen wir am zweiten Ende 13 weg und behalten 11, 23 und 24 bei. Beide Uhren und alle übrigen Felder behalten ihre alten Werte. Der Reaktionsfehler hängt dann direkt vom Anteil des zweiten Endes ab.')
tab(['Anteil des zweiten Endes','Grösster Restbetrag','Ergebnis'],
    [['1/2','über 1,72 · 10⁻⁵','Grenze verletzt'],['2⁻⁶⁰','unter 7 · 10⁻²¹','Grenze eingehalten']],[36,32,32])
p('Die Anteilsgrenze ist hinreichend. Ihre Optimalität ist offen. Die zweite Zeile zeigt, warum bei endlicher Toleranz eine beliebig kleine Änderung unentdeckt bleiben kann.',9.8,muted)
end('Gegenprobe     N26, Modus L, D = 1941, a = 0 und W = 2049.     Direkt gerechnet in entscheidung.py.')

start(6,'Ausführung und Nachrechnung','Wie die Verbindung lokal entsteht')
p('Das Signal bei 15 sagt voraus, welche Rolle später gebraucht wird. Es muss weder die Nummer eines künftigen Ereignisses kennen noch eine Nachricht an 13 senden. Die ursprüngliche I1.6-Regel für Meldungen lässt sich an beiden Enden unverändert anwenden.')
head('Wie der zweite Ausgang seine Eltern erkennt')
p('23 und gegebenenfalls 24 melden die gemeinsame Gruppe 4, 5, 6 zusammen mit dem weiteren Elternteil 21. Bei einer solchen Hauptmeldung genügt deren Ursprung als einziger direkter Elternteil. Bei zwei Hauptmeldungen verlangt die Paarregel zusätzlich je eine reine Meldung aus zwei und aus drei Mitgliedern der Gruppe.')
p('11 meldet 4 und 5. Nur 13 meldet alle drei und keinen weiteren Elternteil. Die Identifikation verwendet Gleichheit der jeweiligen Vorgeschichten und die Grösse der Gruppen. Sie bleibt unter Umbenennung erhalten. Ein Warten auf das Ausbleiben späterer Meldungen ist überflüssig.')
head('Zwei Beispiele ausschliesslich mit den Beträgen bei 15')
tab(['C₁₆','C₁₉','R','Schalter','Eltern je Ende'],[
    ['0,0489','0,0133','0,2038','−1','23'],
    ['0,0409','0,0131','0,2080','+1','11, 13, 23, 24']],[16,16,16,19,33],9.6)
p('Im Modus L bei D = 1941, a = 0 und W = 2049 unterscheiden sich die Zweige durch die Wahl bei 2. Insgesamt wurden alle 168 frühen Entscheidungen vor dem Vergleich mit den gewachsenen Ordnungen berechnet. Die direkte Prüfung beider Endereignisse umfasst 5’712 Gleichungstests. Alle bestehen.')
head('Reproduzierbarkeit')
p('Das vollständige Archiv enthält die Beweise, die Daten und die geprüfte Referenz I1.7. Nach dem Entpacken im Paketordner mit Python 3.12 ausführen.')
eq('python3 -IBS verify.py')
p('Die Offline-Ansicht vergleicht D1 bis D4 aus I1.7. Das Prüfpaket untersucht alle Paare von Vorgängermengen.',9.8,muted)
box('Offene Frage für I1.9',
    'Welche wenigen inneren Grössen müssen erhalten bleiben, damit die Verbindung von 13 weiterhin erzwungen wird? Die frühe Präparation und die beiden Gewichtstoleranzen allein reichen dafür nicht aus.',True)
end('Interne Reproduktion. Keine unabhängige externe Replikation. P3 bleibt gesperrt.')
f.save()
