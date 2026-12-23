from pathlib import Path
import sys
root=Path(__file__).resolve().parent
pages=[]
git='https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03/'
lab=git+'experiments/photonic-two-qubit/'
def page(name,title,sub,body):
    n=len(pages)+1
    pages.append(f"""<section id="s{n}"><header><b>X6-QGC-04</b><span>MTP-P0 &nbsp; / &nbsp; {name}</span><b>{n:02d}</b></header><article>
    <h1>{title}</h1><p class="intro">{sub}</p>{body}</article>
    <footer><a href="#s1">X6 · Spectral Astrolabium</a><span>23.12.2026 &nbsp; / &nbsp; P3 HOLD</span></footer></section>""")
def table(z,cls=''):
    def row(x,t):return '<tr>'+''.join(f'<{t}>{v}</{t}>' for v in x.split('|'))+'</tr>'
    h,*b=z.strip().splitlines()
    return f'<div class="scroll"><table class="{cls}"><thead>'+row(h,'th')+'</thead><tbody>'+''.join(row(r,'td') for r in b)+'</tbody></table></div>'
def box(head,desc):return '<aside><b>'+head+'</b><div>'+desc+'</div></aside>'
def equation(t):return '<div class="eq">'+t+'</div>'
import math,csv
sets=git+'research/rax_cqg/dust_collapse/'
def fig(height,body,cap):
    return f'<figure><div class="fig"><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{cap}" viewBox="0 0 700 {height}"><rect width="700" height="{height}" rx="9" fill="#102d42"/>{body}</svg></div><figcaption>{cap}</figcaption></figure>'
def line(pts,col='#91dcd4',lw=2,extra=''):
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{lw}" stroke-linejoin="round" {extra}/>'
def txt(x,y,t,c='#f5fcff',size=15,anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{c}" font-weight="600">{t}</text>'
def rect(x,y,w,h,c,rad=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{rad}"/>'
def dot(x,y,r,c='#f6c779'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
gold='#f6c779';mint='#77dfcd';pale='#a9c8d5'
def layout():
    a=''
    for j in range(8):
        a+=line(f'{28+j*84},41 {28+j*84},217','#23475c',1)
        a+=txt(28+84*j,236,str(j*100),pale,13)
    with (root/'M2.csv').open() as f:
        for r in csv.DictReader(f):
            k=r['station'];x,y,w,h=[float(r[t]) for t in ('x_mm','y_mm','width_x_mm','width_y_mm')]
            x=28+.84*x;y=130-.84*y;w*=.84;h*=.84
            c=gold if k in ['T0','D'] else mint if k.startswith('BD') else '#477284'
            a+=rect(x-w/2,y-h/2,w,h,c,1)
            if k in ['O1','REF']:a+=txt(x,y-10,k,'white',14) if k=='O1' else txt(x-24,y+5,k,'white',15,'end')
            else:
                if k=='PBS':
                    a+=txt(x,176,k,'white',14)+line(f'{x},151 {x},160',pale,1)
                    continue
                lab=30 if k in ['IN','Wprep','T0','Q+','Q-','D','Wmix','Wa','O0'] else 64
                a+=line(f'{x},{lab+6} {x},{y-h/2-3}',pale,1)+txt(x,lab,k,c if c in [gold,mint] else 'white',14)
    a+=line('57,130 160,130 183,127 377,127 402,126.6 639,126.6','#fff',1.7)
    a+=line('461,127 461,179 461,179','#fff')+line('586.6,126.6 586.6,74.1','#fff')
    a+=txt(663,236,'mm',pale,13)+txt(31,182,'M2   /   762,5 × 195 mm',mint,18,'start')+txt(31,205,'T0 · Eingangskontrolle   /   D · Ausgangskontrolle',gold,14,'start')
    return fig(251,a,'Draufsicht der reservierten Flächen. Die weisse Linie zeigt die Hauptrichtung und die Abzweige. Die beiden Prüfplätze sind goldfarben markiert.')
page('Forschungsbericht   /   01–11','Vom Lichtweg zur Faserphase','Der Entwurf M2 schafft Platz für zwei Ortsprüfungen. Der entscheidende Test folgt am Ausgang. Welche relative Phase gelangt tatsächlich in jede der beiden Fasern?',layout()+'''
<nav><a href="#s2">Mechanik</a><a href="#s4">Wegnachweis</a><a href="#s6">Phase</a><a href="#s9">Moden</a><a href="#s10">Rechner</a><a href="#s11">Prüfablauf</a></nav>'''+
box('Entscheid für MTP-P0','M2 als Stellprobe weiterverfolgen. Der berechnete Platz reicht im Luftmodell. Vor einem Aufbau muss der reale Strahl durch beide Versetzer nachgewiesen werden. Der Pilot allein kann die Ausgangsphase nicht garantieren.')+
table('''Prüfung|Was die Rechnung ergibt|Was noch fehlt
Einbau|19 Flächen, 171 Paare, mindestens 2,5 mm Abstand|Bauteile, Werkzeugzugang, räumliche Hüllkurven
Ortsbild|Ein bewegter Einzelfleck müsste im Beispiel rund 1,994 mm überstreichen.|Unabhängige Obergrenze der Bewegung
Phasenbezug|4,4043 mrad unter den gewählten Grenzen, Ziel 5 mrad|Externes Normal, Drift und beide Fasermoden''')+
'''<h2>Was dieser Stand aussagt</h2><p>Wir haben Geometrie, Messfolge und Fehlergrenzen an Rechenbeispielen geprüft. Der Zwei-Qubit-Aufbau bleibt ein eigener Referenzversuch. Die Studie liefert weder einen Einphotonennachweis noch eine Aussage zur Dynamik von CST-DUST.</p>
<p class="cap"><b>Rechenstudie v0.1</b> · Integration NOT_READY · Hardware und CHSH NOT_RUN · Montage HOLD</p>''')
page('Mechanik','Zwei freie Prüfplätze einplanen','Die geplante 405/810-nm-Sagnac-Quelle bleibt auf dem Basistisch. Ab FC_A+ führt eine Faser auf einen eigenen Träger mit 75 mm Strahlhöhe. Das lässt die Referenzmessung getrennt prüfbar.',
table('''Variante|Feld in mm|O0 / O1 in mm|Öffnung BD2
QGC-02|680 × 195|610 / 617,5|13,081 mm¹
M1 breit|687,5 × 195|617,5 / 617,5|12,920 mm
M1 eng|687,5 × 195|617,5 / 617,5|9,370 mm
M2 eng|762,5 × 195|692,5 / 692,5|9,278 mm''','nums')+'''
<p class="cap">¹ Konservative Hülle über die gesamte Strecke. Für M1 und M2 gilt je das örtliche Maximum im Versetzer. Die Spalten O0 und O1 nennen geometrische Achslängen zwischen Linsenebenen in Luft.</p>
<h2>Wie der Träger wächst</h2>
<p>M1 verschiebt O0 um 7,5 mm nach aussen. M2 schiebt zwei 35 mm breite Felder mit je 2,5 mm Abstand ein. Der erste Platz T0 liegt vor der Maske. Er dient zur Ein- und Auskopplung für eine Abbildung der Testebene und zur getrennten Polarisationsprüfung. Der zweite Platz D liegt nach BD2. Dort sollen sich alle drei Orte abbilden und die beiden Seiten getrennt überwachen lassen.</p>'''+
table('''Ort|Mitte x / y in mm|Aufgabe im Prüfentwurf
BD1 → T0|177,5 / 2 → 227,5 / 2|Trennen, Abbildung justieren
Test → Wt|265 / 2 → 327,5 / 2|Wegmaske und Phaseneinstellung
BD2 → D|427,5 / 4 → 477,5 / 4|Tausch prüfen, Seiten erfassen
Tap → Wmix|515 / 4 → 552,5 / 4|Pilot abgreifen, Durchgang vergleichen
PBS → O0|665 / 4 → 727,5 / 4|Analysieren, O1 bei 665 / 66,5''')+
box('Stellprobe vor der Montage','Vier A4-Blätter bei 100 % drucken. Beide Kontrollstrecken messen und die Passkreuze zur Deckung bringen. Die Rechtecke sind Platzreserven. Bohrungen, Randzugaben, Faserradien, Schrauben, Kabel und ein externer Referenzplatz sind offen.')+
'''<p>Die Felder Q+ und Q− sind 22,5 × 90 mm gross. Für einen angenommenen Schwenkradius von 45 mm ist zwischen 30 und 120 mm Höhe Platz zu prüfen. Wmix darf im aktuellen Plan nur 30 mm axial beanspruchen. Bei 35 mm sinkt sein Abstand zu REF auf null.</p>''')
page('Strahlrechnung','Eine schmalere Taille hat ihren Preis','Die zweite Lösung der symmetrischen Faserkopplung entlastet den Versetzer. Sie macht die Kopplung zugleich empfindlicher auf Wegänderungen und verlangt eine eigene Anpassung für REF.',
'''<h2>Modell mit zwei dünnen Linsen</h2><p>Wir nehmen 810 nm, einen Fasermodenradius r von 2,5 µm und f = 8 mm an. Der Abstand jeder Faser zur Linsenhauptebene ist f + δ. Aus der Linse folgt q = −f − f²/(δ + iz) mit z = πr²/λ. Eine Taille in der Mitte verlangt Re(q) = −L/2. Mit b = L/2 − f ergibt sich</p>'''+
equation('bδ² − f²δ + bz² = 0 &nbsp; · &nbsp; w² = −λ / [π Im(1/q)]')+'''
<p>Für M2 mit L = 692,5 mm liefert die grössere Wurzel δ = 186,051 µm. Die Taille liegt bei x = 381,25 mm, ihr Radius bei 106,60 µm. Die Rayleigh-Länge beträgt 44,07 mm. Diese Werte gelten für beide Achsen im Luftmodell.</p>'''+
table('''Feld|Radius in der Mitte|Breite nominal|Mit Reserve
BD1|0,5042 mm|7,4521 mm|8,0367 mm
Test|0,3007 mm|6,0437 mm|6,5140 mm
BD2|0,1545 mm|9,2781 mm|9,6690 mm
D vor Auswahl|0,2560 mm|9,7704 mm|10,2153 mm
Tap nach Auswahl|0,3406 mm|2,2863 mm|2,7777 mm''','nums')+'''
<p class="cap">Breite = Abstand äusserster Orte + 6 × grösster Radius im Feld. Letzte Spalte aufgerundet für λ ≤ 814 nm, w₀ zwischen 0,100 und 0,115 mm, bis zu 10 mm mehr effektiven Abstand zur Taille und 0,10 mm Fehler je Seite.</p>'''+
box('Am zweiten Versetzer bleibt sehr wenig Spiel','Bei tatsächlich freien 10 mm bleiben für BD2 rund 0,166 mm je Seite. D braucht vor der Auswahl mehr als 10 mm. Eine zentrale Öffnung von y = 2 bis 6 mm hätte dort rund 0,89 mm Abstand zur nächsten 3w-Hülle. Ohne Seitensperre braucht Tap 10,778 mm.')+'''
<p>Verkürzt sich der effektive Transport um 30 mm, sinkt die ideale Faserkopplung bei fester Einstellung von 100 auf 89,62 %. Auf der nur 542,5 mm langen REF-Strecke bleiben 25,67 %. Rechnerisch passen dort f = 4,612 und Abstand 4,717 mm. Vor der Auswahl sind die realen Strahlmatrizen für beide Achsen und Polarisationen, Grenzflächen, Strahlversatz und Verluste zu bestimmen.</p>''')
def imageplot():
    x=lambda a:round(87+88*(a+1),2)
    a=''
    for l,r,name in [(-.8,.8,'L₀'),(1,3,'U₂'),(3.2,4.8,'L₄')]:
        a+=rect(x(l),32,x(r)-x(l),123,'#245364' if l!=1 else '#484d4a')+txt(x((l+r)/2),23,name,gold if l==1 else mint)
    a+=line(f'{x(-1)},155 {x(5)},155',pale,1)
    for j in range(7):a+=txt(x(j-1),176,j-1,pale,14)
    pts=[]
    for i in range(601):
        y=i/100-1;v=155-108*(math.exp(-2*((y-.1)/.300708)**2)+math.exp(-2*((y-3.9)/.300708)**2))
        pts.append(f'{x(y)},{v:.2f}')
    a+=line(' '.join(pts),mint,3)+txt(652,176,'mm',pale,14)+txt(x(2),87,'Brücke',gold,16)
    return fig(193,a,'Synthetisches Profil vor der Maske. Für die Auswertung werden die drei markierten Streifen in derselben Belichtung integriert.')
page('Ortsnachweis','Welche Bewegung würde zwei Flecken erklären?','Wir prüfen eine benannte Gegenhypothese. Zu jedem Zeitpunkt steigt das Querprofil bis zu einem Maximum und fällt danach wieder ab. Die Lage darf sich während der Aufnahme ändern.',
imageplot()+'''
<p>Die äusseren Streifen liegen bei y = 0 und 4 mm mit je 1,6 mm Breite. Die Brücke reicht von 1 bis 3 mm. L₀ und L₄ sind simultane Untergrenzen der äusseren Leistungen. U₂ ist die Obergrenze der Brücke. Alle drei verwenden dieselbe Skala, Integrationshöhe und Zeitbasis.</p>'''+
equation('Δ<sub>min</sub> = max(0, &nbsp;2 mm − 1,6 mm × U₂ / min(L₀, L₄))')+
'''<p><b>Herleitung.</b> Alle Maxima sollen in einem Intervall der Breite Δ liegen. Links davon ist das Profil auf der Brücke mindestens so hoch wie der Mittelwert im linken Streifen. Rechts gilt das Gegenstück. Zusammen überdecken diese Teile mindestens 2 mm − Δ. Zeitintegration und Umstellen liefern die Schranke.</p>
<h2>Rechenbeispiel für M2</h2>
<p>Bei gleichen Leistungen, w = 0,300708 mm, 0,10 mm Versatz nach innen und 0,002 absoluter Unsicherheit je Streifen ergeben sich L₀ = L₄ ≈ 0,497999 und U₂ ≈ 0,002000. Ein einzelner solcher Fleck müsste mindestens rund 1,99357 mm Bewegung zulassen.</p>'''+
box('Nur eine unabhängige kleinere Obergrenze schliesst das Modell aus','Eine hinreichend schnelle, getrennte Ortsreferenz muss auch Zwischenzeiten abdecken. Bei Gleichheit, fehlender Bewegungsgrenze oder einer verschwindenden Untergrenze bleibt die Prüfung offen.')+
'''<p class="cap">Ein Strahl, der abwechselnd bei 0 und 4 mm verweilt, kann genau dieses Zeitmittel erzeugen. Doppelbilder, räumlich mehrgipflige Moden und klassische Interferenz werden durch die Ungleichung ebenfalls nicht ausgeschlossen.</p>''')
def swaps():
    a=''
    for panel in range(2):
        o=panel*345
        a+=txt(o+175,25,['Tausch','Identität'][panel],mint,17)
        for j,site in enumerate([8,4,0]):
            y=53+44*j
            a+=line(f'{o+42},{y} {o+292},{y}','#3b5e70',1)+txt(o+315,y+4,site,pale,14)
        for x,t in [(62,'BD1 aus'),(175,'Platten'),(281,'BD2 aus')]:a+=txt(o+x,176,t,pale,13)
        for j,(src,pol,c) in enumerate([(97,'H',gold),(141,'V',mint)]):
            tgt=[97,97][j] if panel==0 else [53,141][j]
            post=['V','H'][j] if panel==0 else pol
            a+=line(f'{o+62},{src} {o+204},{src} {o+257},{tgt} {o+280},{tgt}',c,3)
            a+=dot(o+62,src,5,c)+txt(o+42,src-8,pol,c)+txt(o+174,src-9,post,c)
            a+=dot(o+280,tgt,4 if not j else 3,c)
    a+=line('350,17 350,166','#477284',1)
    return fig(190,a,'Einzelwege bei Sollphase null. Die Zahlen rechts geben den Ort in Millimetern an. Die Farben verfolgen den Ursprung des Teilfeldes.')
page('Ortskontrollen','Den Tausch gezielt umkehren','Der Test braucht eine Gegenstellung, in der die beiden Einzelwege nach BD2 getrennt bleiben. So lässt sich ein gemeinsamer heller Punkt auf seine Herkunft prüfen.',
swaps()+'''
<p>BD1 versetzt H um +4 mm. V läuft geradeaus. Die Folge Q(+45°), W(45°), Q(−45°) tauscht beide Polarisationen. BD2 bringt dann beide Anteile nach y = 4 mm. Für die Gegenstellung dreht die letzte Viertelwellenplatte um 90°. Auf gleicher Achse summieren sich die Verzögerungen ideal zu 2π. Allein Wt zu drehen genügt nicht.</p>'''+
table('''Gruppen pro Richtung|Aufgabe|Erforderliche Kontrolle
2 Profile|Plus und Minus vor der Maske|Gemeinsame Aufnahme aller drei Streifen
16 Masken|O, H, V, C × Orte 0, 4 × Polarisation H, V|Durchlass, Sperrung, Verluste und Fremdlicht
4 Einzelwege|Zwei Ursprünge × Tausch und Identität|Orte 0, 4, 8 und übrige Leistung''')+'''
<p>O öffnet beide Orte, H nur 4, V nur 0 und C keinen. Die Maskennamen bezeichnen Orte. Eine Maske, die nur nach Polarisation trennt, könnte sonst die erwarteten Zahlen liefern. Darum beide Polarisationen an jedem Ort einzeln einspeisen und denselben räumlichen Modus sichern.</p>'''+
box('44 Gruppen in Hin- und Rückfolge','Bei einer passiven Maske mit Wirkung 0 ≤ E ≤ I gilt für jede Polarisation T ≥ max(0, L(H) + L(V) − 1) und T ≤ min(1, U(H) + U(V)). Das folgt aus der Spur und den Eigenwertgrenzen von E. Bei wechselnder Mode entfällt die Folgerung.')+'''
<p class="cap">Rückkehr der letzten Platte, Abbildung vor und hinter der Maske, Dunkelbilder, spektrale und räumliche Verzerrungen sowie unbeobachtete Leistung separat prüfen. Eine Leckintensität von 1 % kann kohärent einen Zustandsabstand von 0,0995 verursachen.</p>''')
page('Externe Referenz','Wer legt die positive Phase fest?','Stellglied und Pilot können denselben Vorzeichenfehler haben. Eine dritte, unabhängig orientierte Referenz muss am durchgehenden Strahl vor Wmix ansetzen.',
'''<p>Für die Eingangspräparation σ = ±1 gilt mit Wprep bei ±22,5° und Wt bei (45° + φ/4) modulo 90° hinter BD2 ideal (H,V) = (σ exp(iφ),1)/√2. Der Pilot liest x = σ cos φ und y = −σ sin φ. Werden die Phase und der Y-Kanal zugleich umgekehrt, zeigt der Pilot weiter den erwarteten Winkel an.</p>
<h2>Vier Schritte mit eigener Bezugsrichtung</h2>
<p>Im Kalibrierbetrieb den Durchgang hinter Tap vor Wmix über einen rückstellbaren Abgriff auf einen getrennten Messplatz abbilden. Dort erhält H die unabhängig bekannte Zusatzphase δ. Zwei eigene lineare Empfänger messen gleichzeitig die Diagonalen. Referenzlicht, Geometrie und Phasenrückführung sind eigens zu qualifizieren.</p>'''+
equation('d(δ) = (I₊ − I₋)/(I₊ + I₋) = σ R cos(φ + δ) + b<br>z = σ [d(0) − d(π) + i (d(3π/2) − d(π/2))] / 2<br>φ<sub>ext</sub> = arg z')+
'''<p>Ein konstanter Offset der normierten Differenz fällt heraus. Die Intensitäten müssen zuvor unabhängig korrigiert sein. Bei Sättigung, ungesichertem Nullpunkt, nichtpositiver Summe oder |z| &lt; 0,90 bleibt die Auswertung gesperrt.</p>'''+
table('''Blindprüfung|Vorhersage|Grund für ein Veto
Positiver Schritt im V-Weg|Externe Phase steigt lokal mit.|Umgekehrter Winkelsinn
φ = 90°|Gemeinsame Umkehr von Pilot und Stellglied ergibt extern π Abstand.|Gemeinsame Umkehr auch des Normals bliebe unsichtbar.
φ = 45° und 135°|Die Störung 0,010 sin(2φ) rad fällt mit ±10 mrad auf.|Die vier Kardinalpunkte allein übersehen sie.''')+
box('Unabhängigkeit heisst getrennte Fehlerquellen','Eigenes Wegnormal, eigene Null, eigene Portzuordnung und Auswertung. Die Kontrollserie darf nach dem Einfrieren nur bestätigen oder sperren. O0 und O1 liefern keine Nachkalibrierung.')+
'''<p class="cap">Die positiven optischen Wege vor und nach dem Tausch sind in derselben Konvention unabhängig festzulegen. Ein ungesichertes gemeinsames Vorzeichen bleibt ein offener Fehler.</p>''')
def pulse():
    a=rect(93,35,514,99,'#21485c')+rect(59,35,6,99,mint)+rect(635,35,6,99,mint)
    a+=line('60,133 640,133',pale,1)+line('91,89 610,89',pale,1,'stroke-dasharray="5 5"')
    a+=line(' '.join(f'{93+514*j/160:.1f},{133-88*math.sin(math.pi*j/160)**2:.2f}' for j in range(161)),gold,3)
    a+=txt(350,24,'10 mrad trotz gleicher Randwerte',gold,16)+txt(625,93,'5',pale,13)
    a+=txt(62,155,'Pilot',mint)+txt(350,155,'Signal   /   90 ms')+txt(638,155,'Pilot',mint)
    return fig(173,a,'Gegenbeispiel mit 10 sin²(πt/90 ms) mrad während des Signals. Beide Randpiloten sehen null. Eine Steigungsgrenze muss aus einer anderen Messung kommen.')
page('Zeitbezug','Die Mitte des Zeitfensters absichern','Die frühere Driftannahme von 0,1 rad/s ergibt bereits 5,06 mrad bis zum nächsten Pilotzeitpunkt. Das überschreitet das gesamte 5-mrad-Ziel.',
pulse()+'''
<p>Im Entwurf folgen auf 1 ms Pilot je 4,5 ms Dunkelzeit vor und nach 90 ms Signal sowie 1 ms Nachpilot. Zum nächsten Pilotzentrum sind es höchstens 50 ms. Mit halber Integrationszeit und 0,1 ms Zeitunsicherheit rechnen wir mit 50,6 ms.</p>'''+
table('''Beitrag|Betrag in mrad
Grösserer angezeigter Abstand der Randpiloten zum Ziel|1,000000
Statistik des Piloten im Lauf und im Vergleich|2 × 0,318175
Gemessener Abstand zum unabhängigen Normal, höchstens|0,250000
Unabhängige Referenz einschliesslich Schrittfehler|0,412406
Veränderung der Beziehung und Umschaltfehler|0,200000 + 0,250000
Drift bei maximal 0,020 rad/s|1,012000
Summe vor dem Ausgangsmodus|3,760756''','nums')+
box('Der Aufwand liegt im Normal','Für den externen Schritt samt Null sind 0,100 mrad angesetzt. Bei 810 nm entspricht das 12,89 pm optischem Weg. Für die Veränderung innerhalb der Vierergruppe bleiben 0,050 mrad. Bei 0,020 rad/s sind das höchstens 2,5 ms Abstand zur Bezugszeit.')+
'''<p class="cap">Regelung mit bekanntem Pluszweig vor der Mischwahl. Dann denselben vorab festgelegten Zweig an beiden Rändern prüfen. Der Nachpilot hat nur Vetorecht. Bei einem gesperrten Weg oder einer gemittelten Mischung fehlt ein steuerbarer Phasenzeiger.</p>''')
page('Kalibrierplan','Elf Kombinationen über das Spektrum','15 logische Einstellungen ergeben elf verschiedene Kombinationen aus Vorzeichen und Phase. Die Pluspräparation schliesst 270° ein. Jede Kombination wird aus zwei Richtungen angefahren.',
table('''Kontrolle|Rechnung|Vierergruppen
Spektrale Phase|11 × 2 × 3 Projektionen × 129 Frequenzen|8 514
Räumliche Phase|11 × 2 × (9 Proben + 2 Gegenproben)|242
Reserve|Blind- und Nullkontrollen, noch auszuarbeiten|460
Obergrenze|Je vier externe Phasenschritte|9 216''','nums')+
'''<p>Die drei Projektionen sind die zentrale Bezugsmode und die separat rekonstruierten Ausgangsmoden. Gleiche rückprojizierte Moden über die Analysestellungen sind Voraussetzung. Andernfalls steigen Gruppenzahl und statistischer Aufwand.</p>
<h2>Wie fein muss das Raster sein?</h2>
<p>Sei Γ der gewichtete Mittelwert des relativen Phasenfaktors gegenüber der Mitte. Wir verwenden das 3-nm-Szenario von QGC-03 mit 0,05 ps Restlaufzeit und 0,005 ps² Dispersion. Zum berechneten Abstand von eins kommen Interpolation, Referenzfehler, Übertragsänderung, Gewichtsunsicherheit und die Masse ausserhalb des Rasters.</p>'''+
table('''Stützstellen|Band um 810 nm|Obergrenze für ‖1−Γ‖|Ziel sin(0,003)
33|±1,0 THz|0,003552803|überschritten
65|±1,5 THz|0,003083577|überschritten
129|±1,5 THz|0,002966517|eingehalten''','nums')+
'''<p class="cap">Schritt 23,4375 GHz beim letzten Raster. Gefordert sind unter anderem eine unabhängige Krümmungsgrenze M ≤ 0,421482 THz⁻², höchstens 0,00005 summierter Gewichtsfehler und ein belegtes Partnerspektrum. Der Spielraum bis zur Zielgrenze beträgt nur rund 0,0000335.</p>'''+
box('Statistische Annahme, keine gemessene Datenrate','Für höchstens 100 000 Pilotablesungen werden je Quadratur 10⁹ unabhängige Beiträge angesetzt, extern je Schritt 10¹⁰. Die Teilfehlerraten sind 0,0005 und 0,00025. Die Zahl der Digitalwerte allein belegt diese Annahmen nicht.')+
'''<p class="cap">Die Fensterplanung beansprucht bis zu 79 344 + 9 216 Pilotablesungen. Für die Gesamtentscheidung fehlen noch die übrigen Fehlerraten, die Bedingungen des realen Rauschens und die unabhängige Qualifikation des Normals.</p>''')
def phasefig():
    a=''
    for i,(d,n,t) in enumerate([(0,'Fläche','0 mrad'),(30,'Faser','+5,818 mrad')]):
        x=181+338*i
        for j in range(-6,7):
            l=x+j*19
            a+=line(f'{l-9},40 {l+9},123','#416072',1.6)
        a+=line(f'{x},38 {x},128',pale,1,'stroke-dasharray="4 4"')
        a+=f'<ellipse cx="{x+d}" cy="81" rx="{115 if i==0 else 57}" ry="31" opacity=".38" fill="{mint if i==0 else gold}"/>'
        a+=dot(x+d,81,5,mint if i==0 else gold)+txt(x,24,n)+txt(x,146,t,mint if i==0 else gold,17)
    return fig(165,a,'Prinzipbild mit überzeichneter Verschiebung. Derselbe lineare Phasengradient wird bei zentrierter und seitlich versetzter Gewichtung unterschiedlich gelesen.')
page('Modenprüfung','Hoher Kontrast kann täuschen','Bei M2 kann ein idealer Flächenpilot 99,782 % Kontrast und null Phasenfehler anzeigen. Zugleich sieht die Ausgangsfaser 5,818 mrad Abweichung. Das reicht, um das Ziel zu verfehlen.',
phasefig()+'''
<p>Wir rechnen alle Felder auf Tap zurück und entfernen dieselbe Wellenfrontkrümmung. Die Teilfelder unterscheiden sich um den Vektor d im Ort und a in der Neigung. Die Fasermode weicht um s und b von der Mitte ab. Bei gleich breiten Gaussfeldern und k = 2π/λ ergibt das komplexe Überlappintegral</p>'''+
equation('δ<sub>Faser</sub> = k (a · s − b · d) / 2')+
'''<p>Das Beispiel setzt d = b = 0, a = 50 µrad und s = 30 µm in derselben Richtung. Am M2-Abgriff ist w = 0,34062 mm. Der ideale Koppelanteil beträgt immer noch 99,119 %. Die Neigungen sind um d/R und s/R zu korrigieren. Schon 5 µm bei R = 148,27 mm ergeben 33,72 µrad.</p>
<h2>Neun Stellungen und zwei zurückgehaltene Ausgänge</h2>
<p>Die externe Referenz prüft das Zentrum und je Querachse die Lagen ±0,10 mm sowie Kippungen ±600 µrad. Aus den paarweisen Phasendifferenzen folgen aᵢ = Δφᵢ/(k × 0,10 mm) und dᵢ = −Δφᵢ/(k × 0,00060). Mit 0,512406 mrad je Probe sind die Unsicherheitsradien 1,869 µrad und 0,312 µm. Bei 100 µm Verschiebung die lokale Neigung um 674,44 µrad nachführen. Sonst täuschen 2 µm Versatz im Modell 13,49 µrad Neigung vor. Beide Ausgänge separat vergleichen.</p>'''+
box('Ohne Grobmessung ist die Lösung mehrdeutig','Eine Verkippung von 16,2 mrad kann an allen neun Stellungen dieselben Winkel wie null liefern. Vorher Lage und Neigung unabhängig eingrenzen. Die maximale wahre Paardifferenz samt Fehler muss unter π liegen.')+
'''<p class="cap">Die Mittenprobe allein sichert weder das Spektrum noch die Rückkehr aus dem Diagnosebetrieb. Die Ableitung, die Grenzen für die Zweige und die numerischen Gegenproben stehen im Paket unter Moden.md.</p>''')
def sliders():
    out='<div class="live" id="calc"><h2>Rechenprobe am Tablet</h2><small>Die Regler ändern nur dieses Szenario im Browser. Alle nicht gezeigten Annahmen bleiben fest. Auch bei erfüllten Teilzielen bleibt die Montage gesperrt.</small>'
    for i,(key,label,low,high,step,val) in enumerate([('D','D · Teilfelder in µm',0,8,.1,2),('A','A · Neigung in µrad',0,100,1,25),('S','S · Faserlage in µm',0,35,.5,5),('B','B · Faserkippung in µrad',0,100,1,20),('V','Drift in rad/s',0,.1,.001,.02),('T','Bewegungsgrenze in mm',0,4,.01,1.5),('O','Freie Breite BD2 in mm',9,12,.01,10)]):
        if i in (0,2,4,5):out+='<div class="controls">'
        out+=f'<label>{label} · <output id="{key}Val"></output><input id="{key}" type="range" min="{low}" max="{high}" step="{step}" value="{val}"></label>'
        if i in (1,3,4,6):out+='</div>'
        if i==4:out+='<div class="readouts" aria-live="polite"><b id="resultPhase"></b><b id="resultP"></b><span id="crit"></span></div>'
    return out+'<div class="readouts"><span id="motion"></span><span id="width"></span></div><small>Ortsvergleich mit dem synthetischen Bild auf Seite 4. Die freie Breite wird mit der M2-Hülle aus Seite 3 verglichen. Negative Reserve bedeutet Platzmangel.</small><button type="button" id="reset">M2 zurücksetzen</button></div>'
page('Fehlerbudget','Zwei Grenzen gleichzeitig prüfen','Die Mittenphase soll innerhalb von 5 mrad bleiben. Für die bedingte Ausgangswahrscheinlichkeit prüfen wir separat einen optischen Teilfehler von höchstens einem Prozentpunkt.',
sliders()+'''<p>D und A begrenzen die Abweichung der beiden Teilfelder in Ort und Neigung. S und B begrenzen die jeweilige Fasermode relativ zur Mitte. Alle Grenzen sind Vektorbeträge samt Unsicherheit. Wir setzen für das gesamte verwendete Band 0,27 ≤ w ≤ 0,35 mm und k ≤ 7 800/mm voraus.</p>'''+
table('''D / A|S / B|Mittenphase|Teilfehler in Prozentpunkten
2 / 25|5 / 20|4,4043 mrad|0,7565
2 / 25|10 / 20|4,8918 mrad|0,8209
2 / 25|5 / 50|4,6383 mrad|1,0088
4 / 50|10 / 40|6,3348 mrad|1,2891''','nums')+'''
<p class="cap">D und S in µm, A und B in µrad. Werte auf vier Stellen aufgerundet. In der dritten Zeile bleibt die Phase im Ziel, während die ungleichen Koppelanteile den zweiten Grenzwert verletzen.</p>
<h2>Wie die erste Zeile entsteht</h2>'''+
equation('3,760756 mrad + 0,643500 mrad ≈ 4,40426 mrad')+
table('''Beitrag zur bedingten Wahrscheinlichkeit|Prozentpunkte, gerundet
Relative Amplitude, Phase und Normierung beider Ports|0,37970
Unterschiedliche Gesamtübertragung der Ports|0,05964
Relative spektrale Phase der Bezugsmode|0,14835
Gleich gewichtete acht Analysestellungen|0,16873''','nums')+
'''<p>Wir verwenden die direkte Referenz für die gesamte Phase des Tauschs. Seine Verlustgrenze bleibt bei 0,000992 je Anteil. QGC-03 liefert das Analysatorszenario mit λ/300, 0,05° festem Achsfehler und 0,01° Zusatzfehler. Die Rechnung erfordert dieselbe Präparation und spektrale Gewichtung über alle Umkehrzellen.</p>'''+
box('Die verbleibenden 0,244 Prozentpunkte sind kein Freigabenachweis','Präparation, Bildfehler, Rückreflexe, Seitenlicht, Übertrag auf das B−-Ensemble, ungleiche Detektoren und ausserhalb des Modellbereichs registrierte Anteile bleiben zu prüfen. Auch die Änderung der Pilotmode braucht eine eigene Grenze.'))
page('Prüfablauf','Was vor der ersten Messung fehlt','Zuerst muss die Mechanik ohne Strahl bestehen. Danach braucht jede Änderung am Aufbau einen dokumentierten Rückkehrtest. Die Bestätigungsdaten bleiben bis zur Festlegung aller Regeln gesperrt.',
table('''Schritt|Nachweis vor dem Weitergehen
1 · Träger|Stellprobe, Toleranzen, 3D-Schwenkraum, Justagezugang, Werkzeuge, Kabel und reale freie Öffnungen dokumentieren.
2 · Grundaufbau|Sicherheits- und Laborfreigaben, Quelle, Spektren, B±-Zuordnung, Abschirmung, Zeitbasis und Dunkeltrennung unabhängig prüfen.
3 · Ortskontrolle|44 Gruppen plus Kalibrierbilder erfassen. Bewegung, Doppelbilder, alle drei Ausgangsorte und Verluste bilanzieren.
4 · Phase|Vorzeichen und Null unabhängig sichern. Pilot an getrennten Daten einstellen. Einstellung fixieren, dann Referenz- und Blindserie bewerten.
5 · Übertrag|Beide Ausgangsmoden, Frequenzen, Drift, Rückkehr und Gültigkeit für die B−-Auswahl belegen. Vorab alle Fehler und Abbruchregeln registrieren.
6 · Bestätigung|O0, O1, B+ und B− getrennt archivieren. Für jedes gültige B− kein, nur 0, nur 1 oder beide Signale zählen. Rohdaten und Vetoentscheidungen wiedergeben.''')+
'''<h2>Wann die Prüfung stoppt</h2><p>Vor dem Lauf führen fehlende Voraussetzungen zu NOT_READY. Bei Vertragsbruch die Serie als INVALID sichern. Eine unentscheidbare Ortsprüfung bleibt INCONCLUSIVE. Keine stillen Wiederholungen. Auch der separate CHSH-Versuch und die Prüfungen aus QGC-03 bleiben offen.</p>'''+
box('Reproduktion ohne Geräte','ZIP entpacken und im Paketordner mit Python 3.12 <code>python3 -IBS verify.py</code> ausführen. Der Prüfer vergleicht SHA-256-Werte, rekonstruiert Tabellen und Rechenläufe und prüft die Sperren. Der leere Messbogen bleibt NOT_READY.')+
f'''<h2>Bezugsstand und Quellen</h2><p class="cap">Projektstand <a href="{git}">bbb4f2b</a> · <a href="{sets}x6_qgc_02_v0_1/pruefung/">QGC-02</a> · <a href="{sets}x6_qgc_03_v0_1/pruefung/">QGC-03</a> · <a href="{lab}optics/optikplan-v0.2/">Optikplan</a> · <a href="{lab}laborbetrieb-v0.1/">Laborbetrieb</a>. Die dortige Abnahmevorlage enthält keine Laufkennung. G3 bis G5 und CHSH stehen darin auf NOT_RUN.</p>
<p class="cap"><a href="https://www.attolasers.com/products/sku/PDC1040">Versetzer-Nennmass</a> · <a href="https://www.newport.com/p/9401-M">Halter</a> · <a href="https://pubmed.ncbi.nlm.nih.gov/24922024/">Gaussüberlapp</a> · <a href="https://pubmed.ncbi.nlm.nih.gov/11059603/">Phasenschritte</a>. Eigene bedingte Entwurfsrechnung. Alle Herkunftspfade und methodischen Nachweise stehen im Paket.</p>''')
def document():
    css=(root/'quelle/layout.css').read_text()+'output{color:#09665f;font-weight:700}.live input{min-width:0} .controls label{min-width:0} .live .readouts span{white-space:normal} @media print{section{padding-top:12mm}.eq{margin:11px 0}#s4 figure,#s5 figure{width:94%;margin:8px auto}#s4 p,#s5 p,#s8 p,#s10 p{margin:8px 0}#s8 td,#s10 td{padding:6px 8px}#s10 .scroll{margin:11px 0}#s5 .fig{width:100%}}'
    return f"""<!doctype html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>X6-QGC-04 · Vom Lichtweg zur Faserphase</title><style>{css}</style></head><body><main>{''.join(pages)}</main><script>{(root/'rechner.js').read_text()}</script></body></html>\n"""
if __name__=='__main__':sys.stdout.write(document())
