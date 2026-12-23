from pathlib import Path
import sys
root=Path(__file__).resolve().parent
pages=[]
git='https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f/'
lab=git+'experiments/photonic-two-qubit/'
def page(name,title,sub,body):
    n=len(pages)+1
    pages.append(f"""<section id="s{n}"><header><b>X6-QGC-02</b><span>MTP-P0 &nbsp; / &nbsp; {name}</span><b>{n:02d}</b></header><article>
    <h1>{title}</h1><p class="intro">{sub}</p>{body}</article>
    <footer><a href="#s1">X6 · Spectral Astrolabium</a><span>23.12.2026 &nbsp; / &nbsp; P3 HOLD</span></footer></section>""")
def table(z,cls=''):
    def row(x,t):return '<tr>'+''.join(f'<{t}>{v}</{t}>' for v in x.split('|'))+'</tr>'
    h,*b=z.strip().splitlines()
    return f'<div class="scroll"><table class="{cls}"><thead>'+row(h,'th')+'</thead><tbody>'+''.join(row(r,'td') for r in b)+'</tbody></table></div>'
def box(head,desc):return '<aside><b>'+head+'</b><div>'+desc+'</div></aside>'
def equation(t):return '<div class="eq">'+t+'</div>'
import json
def load(s):return json.loads((root/s).read_text())
g=load('q02_lab/Geometrie.json')
items=load('Stueckliste.json')['items']
prev=git+'research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0/'
def fig(t,cap):return '<figure><div class="fig">'+t+'</div><figcaption>'+cap+'</figcaption></figure>'
def drawing():
    out=['''<svg viewBox="0 0 760 234" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Gemeinsame Platten auf zwei getrennten Wegen zwischen BD1 und BD2. Abgriff vor Wmix, dann getrennte Projektionen.">
    <rect width="760" height="234" fill="#102d40"/>
    <g font-family="Liberation Sans,Arial,sans-serif" text-anchor="middle" font-size="15" fill="#f3faf9">
    <path d="M21 162 H135 L185 64 H666 H736 M666 64 V162 H736" stroke="#60e0ce" stroke-width="3" fill="none"/>
    <path d="M495 64 V162" stroke="#ffcb83" stroke-width="2.5" stroke-dasharray="6 4"/>
    <path d="M135 162 H408 L451 64" stroke="#8eb9ff" stroke-width="3" fill="none"/>
    <g fill="#264e64" stroke="#77a6ba">
    <rect x="125" y="44" width="65" height="136" rx="6" opacity=".62"/><rect x="400" y="44" width="63" height="136" rx="6" opacity=".62"/>
    <rect x="40" y="140" width="19" height="44" rx="3"/><rect x="85" y="140" width="19" height="44" rx="3"/>
    <rect x="213" y="46" width="10" height="36"/><rect x="213" y="144" width="10" height="36"/>
    <rect x="258" y="43" width="15" height="140" rx="4"/><rect x="310" y="43" width="17" height="140" rx="4" fill="#b76d38"/><rect x="364" y="43" width="15" height="140" rx="4"/>
    <rect x="488" y="46" width="14" height="36" rx="3"/><rect x="538" y="43" width="17" height="42" rx="3"/><rect x="580" y="43" width="17" height="42" rx="3"/><rect x="617" y="43" width="17" height="42" rx="3"/><rect x="650" y="48" width="32" height="32" rx="3"/>
    </g><path d="M651 49 L681 79" stroke="#8fe2d5" stroke-width="2"/>
    <g fill="#60e0ce"><circle cx="733" cy="64" r="5"/><circle cx="733" cy="162" r="5"/></g>
    <circle cx="495" cy="162" r="5" fill="#ffcb83"/>''']
    for x,y,t in [(49,129,'POL'),(94,129,'Wprep'),(156,29,'BD1'),(218,29,'Test'),(265,29,'Q+'),(318,29,'Wθ'),(371,29,'Q−'),(431,29,'BD2'),(495,29,'Tap'),(546,29,'Wmix'),(589,29,'Qa'),(626,29,'Wa'),(666,29,'PBS'),(727,44,'O0'),(727,143,'O1'),(495,188,'REF'),(214,109,'0 · H'),(214,134,'1 · V'),(59,211,'FC_A+'),(316,211,'φ = 4θ − π'),(639,211,'MTP-P0   /   810 nm')]:
        out.append(f'<text x="{x}" y="{y}">{t}</text>')
    return ''.join(out)+'</g></svg>'
def floor():
    rect=dict(g['bd_rectangles'])
    rect['REF']=[440,-58.5,40,70]
    out=['''<svg viewBox="-25 -128 730 255" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Grundriss mit 17 Rechtecken, 680 Millimeter breit, 195 Millimeter tief, in X und Y gleich skaliert.">
    <rect x="-25" y="-128" width="730" height="255" fill="#edf4f5"/>
    <rect x="0" y="-101.5" width="680" height="195" fill="white" stroke="#789aa5"/>
    <g font-size="14" font-family="Liberation Sans,Arial,sans-serif" text-anchor="middle">''']
    for i in range(0,681,100):
        out.append(f'<path d="M{i} -101.5 V93.5" stroke="#d6e4e7" stroke-dasharray="4 4"/><text x="{i}" y="-109" fill="#26485c">{i}</text>')
    for k,(x,y,w,h) in rect.items():
        color='#a4dacf' if k in ('BD1','BD2') else '#f8d4a0' if k in ('REF','Tap','Test') else '#d7e5ed'
        out.append(f'<rect x="{x-w/2}" y="{-y-h/2}" width="{w}" height="{h}" fill="{color}" stroke="#416273" rx="2"/>')
        name={'Wt':'Wθ','Wprep':'Wp','Wmix':'Wm'}.get(k,k)
        shift=-16 if k=='O1' else 21 if k=='REF' else -10 if k=='Tap' else 15
        out.append(f'<text x="{x}" y="{-y+shift}" fill="#102e43">{name}</text>')
    out+=['''<path d="M35 0 H150 L205 -4 H645 M150 0 H360 L420 -4 M590 -4 V-66.5 M440 -4 V58.5" fill="none" stroke="#006359" stroke-width="1.8"/><text x="340" y="115" fill="#183b50">680 × 195 mm   /   z = 75 mm</text><text x="680" y="-109" fill="#26485c">680</text></g></svg>''']
    return ''.join(out)
page('Entscheidung','Zwei Wege hinter einer Faser','Das Modul an FC_A+ erfüllt die 15 Stellungen von MTP-P0 im Idealmodell. Für den Nachweis beider Wege braucht es eine Ortsmessung.',
'''<nav><a href="#s3">Winkel</a><a href="#s4">Wegprobe</a><a href="#s5">Grundriss</a><a href="#s7">Phase</a><a href="#s8">Verluste</a><a href="#s10">Kosten</a><a href="#s11">Freigabe</a></nav>'''+
fig(drawing(),'Funktionsschema in Ausbreitungsrichtung. Der Abstand der Wege ist überhöht. BD1 trennt die Polarisationen. Drei gemeinsame Platten tauschen sie und stellen die Phase ein. BD2 führt die Nutzfelder zusammen. REF ist ein separater Pilotweg.')+
'''<h2>Entwurfsentscheidung</h2><p>Zwei gleichgerichtete Strahlversetzer und drei gemeinsame Wellenplatten kodieren die Information in Ort und Polarisation. Die Lösung mit zwei räumlichen Kopplern bleibt eine Vergleichsvariante.</p>'''+
table('''Prüfung|Befund|Folge
Solloperation|6 498 numerische Vergleiche und exakte Prüfung an acht Phasen bestanden|Logische Abbildung weiterverfolgen
Eigenständige Wege|Die Endsignale bleiben ohne beide Versetzer gleich|Ortsprofile und vier Maskenzustände fordern
Integration|680 × 195 mm mit Pilotkoppler im Platzmodell|Zusatzplatte vorsehen, Originalaufbau erhalten
Beschaffung|Aperturen, Halter, Pilot und reale Übertragung offen|Erst Lehren und Messkonzept prüfen''')+
box('Entwurfsstand · 23. Dezember 2026','Rechenprüfung bestanden. Hardware und CHSH NOT_RUN. Integration NOT_READY. Fertigung HOLD. CST-DUST P3 HOLD. Die erwarteten Intensitätskurven entstehen auch mit klassischem Licht. Eine Aussage über Quantengravitation folgt daraus nicht.'))
page('Anschluss','Was am Zwei-Qubit-Aufbau bleibt','Der Zusatz beginnt hinter dem geplanten Ausgang FC_A+. Er kann entfernt werden, damit die ursprüngliche Polarisationsanalyse ihren eigenen Referenzlauf behält.',
'''<h2>Quelle und Ereigniswahl</h2><p>Der Projektentwurf verwendet eine 405-nm-Pumpe, einen 10-mm-Kristall aus Typ-II-ppKTP im Sagnac und Paare um 810 nm. Im idealen Singulett mit QA, HA, QB und HB bei 0° kündigt B− ein Photon in A+ an. Bei B+ ist A+ im Einpaarmodell leer. Fehlzuordnungen, Mehrpaare, Hintergrund und Auslöschung sind gesondert zu messen.</p>'''+
table('''Bezug|Modulbetrieb|Kontrolle
FC_A+|Einmodenleitung mit 2 m und FC/PC laut Plan. IN kollimiert, POL selektiert H.|Polarisation hinter der Faser und Transmission zeitabhängig messen.
A−|Definiert abschliessen. Kein fünfter Zählkanal eingeplant.|Leckage separat prüfen. Das Modul bewahrt keine A+/A−-Relativphase.
DET-0 / 1|O0 und O1 nach der neuen Polarisationsanalyse|Beide Ports mit bekannter Eingabe einzeln zuordnen.
DET-2 / 3|B+ als Kontrolle, B− als primärer Partner|Beide Vorzeichen für Überlappungsregeln erfassen.
REF|Tap vor dem Mischer. Eigene Pilotanalyse mit vier linearen Empfängern.|Übertragung des Abgriffs und der Leitung einschliesslich Polarisation prüfen.''')+
'''<h2>Vor jedem Wechsel</h2><p>Steckplan, Kennungen, Nullwinkel, Zeitbasis, Rohdatenformat und Konfiguration festhalten. Nach Rückbau A+ und A− wieder mit DET-0/1 verbinden. Alle sechs paarweisen Zeitlagen, Durchsatz und Referenzlauf neu verifizieren. CHSH und MTP-P0 sind getrennte Messprogramme.</p>'''+
box('Abhängigkeit vom Grundaufbau','In der früheren Stückliste stehen 51 Positionen auf HOLD und 32 auf OPEN. Die vier vorgesehenen Fünfachsaufnahmen sind verplant. Weder Lagerbestand noch eine qualifizierte Quelle sind belegt. Der Referenzlauf bleibt vor einer integrierten Bestätigung erforderlich.')+
f'<p class="cap"><a href="{prev}p0_lab/Anschluss.md">Anschluss und Kollisionsprüfung</a> · <a href="{prev}Messplan.json">Bestehender Messvertrag</a> · <a href="{lab}optics/">Optikunterlagen</a></p>')
page('Übertragung','Welche Platte die Phase erzeugt','Beide Strahlen durchlaufen Q(+45°), W(θ), Q(−45°) in dieser Reihenfolge. Dieselben drei Platten übernehmen Phasenschritt und Polarisationstausch.',
'''<p>H verschiebt sich um d, V läuft geradeaus. Die logischen Moden nach BD1 sind |0⟩ = |d,H⟩ und |1⟩ = |0,V⟩. Wprep bei +22,5° erzeugt aus H den Pluszustand. Ignoriert man die Polarisation nach BD1, bleibt für diesen Eingang eine gemischte Ortsmatrix I/2.</p>'''+
equation('J<sub>δ</sub>(a) = R(a) diag(1, e<sup>iδ</sup>) R(−a) &nbsp; · &nbsp; Q = J<sub>π/2</sub> &nbsp; · &nbsp; W = J<sub>π</sub><br>Q(−45°) W(θ) Q(+45°) = i e<sup>−iφ/2</sup> X D<sub>φ</sub> &nbsp; für θ = 45° + φ/4')+
'''<p>R dreht die erste Basisachse nach (cos a, sin a). D<sub>φ</sub> gibt V den Faktor e<sup>iφ</sup>. X vertauscht H und V. BD2 verschiebt wiederum H. Beide Alternativen erreichen y = d. Die abschliessende Platte Wmix bei +22,5° ergibt mit dem Tausch H<sub>Had</sub> X = Z H<sub>Had</sub>. Der feste Z-Rahmen kehrt für die Auslese die X- und Y-Achse um.</p>'''+
table('''φ|θ nominal|p₀ bei Z|p₀ bei Y|p₀ bei X
0°|45°|1|0,5|0,5
45°|56,25°|0,853553|0,146447|0,5
90°|67,5°|0,5|0|0,5
135°|78,75°|0,146447|0,146447|0,5
180°|0°|0|0,5|0,5
270°|22,5°|0,5|1|0,5''','nums')+
'''<p class="cap">Pluszustand, ideale zentrale Mode. Die Tabelle enthält auch Kontrollwerte ausserhalb der 15 Stellungen. Die Reduktion modulo 90° verändert bei einer idealen Halbwellplatte nur die globale Phase. Mit unabhängig gemessener Zusatzphase χ ist θ = 45° + (φ − χ)/4.</p>'''+
table('''Logisch|Qa|Wa|Sollwert für Plus
Z|0°|0°|cos φ
Y|−45°|0°|−sin φ
X|−45°|−22,5°|0''')+
'''<p>DET-0 bezeichnet den positiven Ausgang. Mit den beiden Zweigen der sechs Mischstellungen ergeben die 15 Stellungen 21 Zeilen in <code>Winkel.csv</code>. Die Werte sind Sollachsen. Reale Nullpunkte, Drehsinn, Reflexionsphasen und Phasensprünge beim Winkelwechsel bleiben zu prüfen.</p>''')
masklive='''<div class="live" id="weg"><h2>Wegprobe im Idealmodell</h2><div class="controls">
<label>Phase <b id="ang">0°</b><input id="f" type="range" min="0" max="360" step="1" value="0"></label>
<label>Wege<select id="arms"><option value="11">Beide offen</option><option value="10">Nur H</option><option value="01">Nur V</option><option value="00">Beide gesperrt</option></select></label>
<label>Auslese<select id="axis"><option>Z</option><option>X</option><option>Y</option></select></label></div>
<label>Retardanz Wθ<select id="ret"><option value="1">π · ideal</option><option value=".75">3π/4 · Gegenprobe</option><option value="0">0 · kein Tausch</option></select></label>
<div class="readouts" id="signals" aria-live="polite"></div><div id="cond"></div>
<small>Pro präpariertem Pluszustand. Das Modell summiert die beiden Seitenorte getrennt von der zentralen Projektion. Verluste im Material sind hier ausgeklammert.</small></div>'''
page('Gegenproben','Die Zählkurve kann täuschen','Selbst die vollständige Polarisationsübertragung kann unverändert bleiben, wenn beide Strahlversetzer fehlen. Die erwarteten Messwerte allein belegen keinen räumlichen Zwei-Pfad-Aufbau.',
'''<p>Bei idealem Tausch rekombinieren die Felder vollständig. Entfernt man BD1 und BD2 gemeinsam, wirkt dieselbe Plattenfolge an einem einzigen Ort. Der Prüfer vergleicht 361 Phasen, drei Achsen und zwei Vorzeichen. Alle 2 166 Ausgangsverteilungen stimmen überein.</p>
<h2>Ortsprüfung vor der ersten gemeinsamen Platte</h2><p>Zunächst die beiden Zentren und Polarisationen hinter BD1 getrennt abbilden. Danach eine gemeinsame Maske in vier Zuständen prüfen. Referenzleistung und Kopplung unabhängig erfassen. Die Phasenregelung bleibt bei einer Wegsperre aus.</p>'''+
table('''Freier Weg|Z bei 0°|Z bei 180°|X bei 90°|Gesperrt
Beide|1 / 0|0 / 1|½ / ½|0
Nur H bei d|¼ / ¼|¼ / ¼|½ / 0|½
Nur V bei 0|¼ / ¼|¼ / ¼|0 / ½|½
Keiner|0 / 0|0 / 0|0 / 0|1''')+
'''<p class="cap">Paare von Wahrscheinlichkeiten für O0 / O1 je idealem Plus-Eingang. Der Nenner bleibt fest. Eine Kante kann auch einen einzigen breiten Strahl halbieren. Erst Ortsbilder, Polarisation, X-Vorzeichen und absolute Bilanz zusammen prüfen die Wegzuordnung.</p>'''+masklive+
box('Eine zweite Täuschung kostet 14,64 % des Lichts','Für die Retardanz δ der mittleren Platte und ideale Viertelwellenplatten gilt q = sin²(δ/2). Der Anteil q erreicht den mittleren Ort. Bei δ = 3π/4 verbleiben 85,36 %. Nach Normierung auf die Mitte ist die Kurve exakt ideal. Die übrigen 14,64 % erreichen Seitenorte. Bei q = 0 ist die bedingte Kurve undefiniert.')+
'''<h2>Weitere Gegenprobe für die Operation</h2><p>Ein Kanal könnte in der X-Basis messen und den gefundenen Zustand neu präparieren. Plus, Minus und deren Mischung würden ihn übersehen. Wprep bei 0° und 45° liefert H und V. Die ideale logische X-Auslese ergibt +1 und −1, der Gegenkanal jeweils null. Auch dieser Test ersetzt keine vollständige Prozesstomografie.</p>''')
page('Mechanik','Ein eigener Träger für 17 Stationen','680 × 195 mm bei 75 mm Strahlhöhe. Kabel, Einhausung, Stellwege, Sperren und die externe Pilotanalyse brauchen weiteren Platz.',
fig(floor(),'Beide Achsen in mm. Wp = Wprep, Wm = Wmix. Die Rechtecke sind Platzhalter ohne Bohrbild. REF liegt auf der Gegenseite von O1.')+
table('''Variante|Fläche in mm|Achsenweg IN bis O0 / O1
Kern|605 × 126,5|535 / 542,5 mm
Mit Blende und Abgriff|680 × 126,5|610 / 617,5 mm
Zusätzlich Pilotkoppler|680 × 195|610 / 617,5 mm
Vier gemeinsame Platten¹|717,5 × 126,5|647,5 / 655 mm
Grössere Halter¹|845 × 126,5|775 / 775 mm
Mach-Zehnder-Vergleich²|495 × 385|687,5 / 687,5 mm''')+
'''<p class="cap">¹ Mit Blende und Abgriff, ohne REF. ² Mit eigener Analyse, ohne die beiden Diagnoseplätze. Die Wege sind geometrische Projektionen.</p>
<p>H01 misst 35 × 50 mm, H04 60 × 40 mm und H05 70 × 40 mm im Modell. Für alle 136 Stationspaare bleiben mindestens 2,5 mm in einer Achse. Bei 50 × 50 mm statt 35 × 50 mm überlappen feste Nachbarpositionen um bis zu 12,5 mm.</p>'''+
box('Warum die Grundplatte frei bleibt','Bei 31 unveränderten Flächen auf 800 × 600 mm verbleiben für ein achsparalleles Rechteck von 680 mm Breite höchstens 77 mm Tiefe. Auch die um 90° gedrehte Ausführung passt nicht. Einzelne umgeordnete Komponenten wurden damit nicht ausgeschlossen.')+
'''<p class="cap">Am Grundaufbau bleiben O04/DM (2,788 mm Überlappung) und MP2/DB/L1B zu klären.</p>''')
page('Moden und Aperturen','Zehn Millimeter sind knapp','Der engste Prüfpunkt ist der zweite Strahlversetzer. Die Lage seiner freien Öffnung bestimmt, welche Strahlen passieren und welche Fehler unbemerkt bleiben.',
'''<p>Rechenszenario in Luft mit λ = 810 nm, Modenfelddurchmesser 5 µm, f = 8 mm und zwei dünnen Linsen. Für den Faserradius r gilt z<sub>f</sub> = πr²/λ und Z = f²/z<sub>f</sub> = 2 640,19 mm. Unmittelbar nach der Eingangslinse gilt q = −f + iZ. Der maximale Radius entlang der betrachteten Strecken beträgt 0,84676 mm.</p>'''+
table('''Strahlorte in mm|Mitte|Öffnung mit 3w je Rand|Reserve je Rand bei 10 mm
0 und 4|2 mm|9,081 mm|+0,460 mm
0 und 4|4 mm|13,081 mm|−1,540 mm
0, 4 und 8|4 mm|13,081 mm|−1,540 mm
0, 4 und 8|2 mm|17,081 mm|−3,540 mm''','nums')+
box('BD2 bleibt auf HOLD','Der erste Plan setzt die Mitte bei y = 4 mm. Eine Versetzung der Aufnahme auf 2 mm erhält im Platzmodell alle 136 Abstände. Die beiden Nutzstrahlen passen dann rechnerisch durch 10 mm. Das Seitenlicht verlangt eine grössere geprüfte Öffnung oder eine separat bilanzierte Abschirmung. Der Strahlverlauf im Kristall bleibt zu prüfen.')+
'''<h2>Was die Rückkopplung verlangt</h2>'''+
equation('η = 1 / [1 + ((L − 2f) / (2Z))²] &nbsp; bei Faserabständen f auf beiden Seiten')+
'''<p>Für L = 610 und 617,5 mm ergeben sich 98,750 % und 98,719 % reine Modenkopplung. Das ideale Modell erreicht mit beidseitig rund 2,78 µm zusätzlichem Abstand rechnerisch über 99,9999 %. Dagegen kostet eine seitliche Verschiebung um 0,566 µm am passenden Faserfokus schon 5 % Leistung. Diese Empfindlichkeiten sind keine Montagevorgabe.</p>
<p>Am Maskenort nach 192,5 mm beträgt w = 0,82707 mm. Bei 4 mm Abstand liegt der ideale Anteil jenseits der Mittelkante bei 6,61 · 10⁻⁷. Ein Kantenfehler von 0,5 mm erhöht den grösseren Anteil auf 1,43 · 10⁻⁴. Beugung und Faserselektion erfordern eigene Messungen.</p>
<p class="cap">Die vereinfachte Hüllrechnung im Mechanikanhang legt die Taille an die Linse und ergibt 9,084 mm. Die Rechnung oben verwendet die verschobene Taille. Reale Materialwege, Aberrationen und Toleranzen sind in beiden Ansätzen offen.</p>''')
page('Phasenführung','Zwei Randmessungen reichen nur bedingt','Ein separater Pilot erfasst den Phasensinn vor Wmix. Der verbleibende Fehler ist nur begrenzt, wenn auch die Bewegung während des dunklen Pilotintervalls unabhängig beschränkt ist.',
'''<p>Für den Zweig s = ±1 misst die simultane Pilotanalyse x = s cos φ und y = −s sin φ. Daraus folgt φ̂ = atan2(−s y, s x). Der Pluspilot korrigiert die Winkelabweichung um −wrap(φ̂ − φ<sub>Soll</sub>)/4. Erst nach dem Verriegeln wird der vorbereitete Zweig gewählt. Randpiloten dürfen die Serie stoppen. Die Ausgänge O0 und O1 bleiben der Regelung entzogen.</p>'''+
equation('Vorpilot 1 ms &nbsp; · &nbsp; dunkel 4,5 ms &nbsp; · &nbsp; Signal 90 ms &nbsp; · &nbsp; dunkel 4,5 ms &nbsp; · &nbsp; Nachpilot 1 ms')+
table('''Annahme im Rechenbeispiel|Fehler in mrad
Restabweichung der beiden Randmessungen|4,000
Pilotstatistik bei mindestens 10⁸ Beiträgen je Quadratur|0,927
Kalibrierung der Quadraturen und unabhängiger Nullpunkt|1,500 + 2,000
Übertrag vom Pilot- zum Signallicht|3,000
Höchstens 0,1 rad/s während längstens 50,6 ms zum nächsten Bezug|5,060
Summe ohne Unabhängigkeitsannahme|16,487''','nums')+
'''<p>Für höchstens M = 9 000 Pilotfenster und α = 0,001 liefert die Hoeffding-Schranke ε = √[2 ln(4M/α)/n]. Bei gemessenem Radius ab 0,90 folgt der Winkel asin(√2 ε/0,90). Diese Rechnung setzt unabhängige ±1-Beiträge je Quadratur voraus. Analoge Empfänger müssen das Rauschmodell erst belegen.</p>
<p>Die Summe entspricht 2,125 nm optischer Wegdifferenz oder bis zu 0,824 Prozentpunkten Fehler in p₀ allein durch die Phase. 722 Zweigprüfungen und 1 500 synthetische Blöcke liefen durch. 29 gezielte Fehler lösten einen Stopp aus.</p>'''+
box('Ein unsichtbarer Puls','Eine zusätzliche Phase von 0,10 sin²(πt/90 ms) rad nur während des Signals lässt beide Randpiloten unverändert. Bei π/2 weicht p₀ am Scheitel um 4,992 Prozentpunkte ab. Ohne unabhängige Driftgrenze bleibt die Aussage unentscheidbar.')+
'''<p class="cap">Einschwingen und Bewegungen kommen zeitlich hinzu. Erforderlich sind optische Sperren, überwachte Dunkelzustände, eine geprüfte Erholung der Detektoren und die Freigabe des zuständigen Labors. Die Zeiten sind keine Steueranweisungen.</p>''')
losslive='''<div class="live"><h2>Verlustrechnung verändern</h2><label>Durchlass nach der Faser und POL <b id="polv"></b><input type="range" id="pol" value="50" min="0" max="100"></label>
<label>Verlust je Platte <b id="plv"></b><input type="range" id="pl" value=".05" min="0" max=".5" step=".01"></label>
<label>Übrige Transmission <b id="restv"></b><input type="range" id="rest" value="45" min="0" max="100"></label>
<div class="readouts" id="throughput" aria-live="polite"></div><div id="needed"></div><small>Rechenbeispiel mit 2 % Abgriff und symmetrischen Ausgängen. Nur für die Signalzeit. Die Parameter sind frei gewählte Szenarien.</small></div>'''
page('Verluste','Was am Ausgang übrig bleibt','Ein zusätzliches Modul mit 20 % Transmission würde im alten Ratenszenario etwa zwölf echte Signalpaare je Sekunde Signalzeit liefern. Der tatsächliche Wert ist offen.',
'''<p>Die ältere Rechnung ergibt 121,119825 Paare/s mit einer 160/5-mm-Sammeloptik. Das Layout verwendet 250/8 mm. Die Hälfte der früheren Rate als Anteil für B− ist eine eigene Näherung, auch wegen des im Projekt angesetzten Leistungsverhältnisses 0,90. Die Annahme von 10 000 geeigneten B− pro Sekunde ergibt q<sub>B</sub> = 0,006056 vor dem Zusatzmodul.</p>'''+
equation('T = r · 0,98 · 10<sup>−7ℓ/10</sup> · R &nbsp; &nbsp; &nbsp; Echte Paare/s ≈ 60,5599 · T')+
'''<p>r beschreibt den Durchlass der Polarisationsauswahl, ℓ den Verlust in dB je Platte und R den Rest einschliesslich zusätzlicher Koppler, Versetzer, Analysewürfel und Sperren. Der angenommene Pilotabgriff beträgt 2 %. Bereits eingerechnete Detektionsverluste werden kein zweites Mal abgezogen.</p>'''+
table('''T|Zusatzverlust|Paare/s|Nur hell¹|Nur dunkel¹
50 %|3,01 dB|30,280|267,50|8,61
20 %|6,99 dB|12,112|108,08|4,52
10 %|10,00 dB|6,056|54,94|3,16
5 %|13,01 dB|3,028|28,37|2,48
2 %|16,99 dB|1,211|12,43|2,07''','nums')+
'''<p class="cap">¹ Erwartete Einzelportereignisse einer Extremstellung für 90 000 B−, Sichtbarkeit 0,95 und unabhängigen Hintergrund je Port mit b = 1 − exp(−10 000/s · 2 ns). Diese weitere Annahme ist keine gemessene Dunkelrate. Leere und doppelte Ereignisse bleiben im Nenner.</p>'''+losslive+
box('Rechenziel für den Rest des Moduls','Mit r = 0,50 und ℓ = 0,05 dB braucht es für T = 0,20 mindestens R = 44,24 %. Bei r = 0,20 ist dieses Ziel bereits mit verlustfreiem Rest unerreichbar. Vor der Detailbeschaffung hat deshalb die Polarisationsstabilität hinter FC_A+ Priorität.')+
'''<p>Ein perfekter Pilot bei der Mittenwellenlänge kann mit p₀ = 0,95 im Signal vereinbar sein. Zwei gleich gewichtete Spektralanteile mit den Phasen ±arccos(0,90) liefern genau dieses Gegenbeispiel bei Sollphase null. Im früheren spektralen Szenario senken 0,25 ps und 1 ps zusätzliche Laufzeit den Überlapp auf 0,9794 bzw. 0,7688.</p>''')
page('Statistik','Zeitfenster statt Mindestzählung','Der Entwurf umfasst 100 Blöcke pro Stellung. Alle gültigen 90-ms-Fenster bleiben erhalten, auch wenn die Zahl der Partner unter ihrem Erwartungswert liegt.',
'''<h2>Hauptauswertung je angekündigtem Partner</h2><p>Über die Eignung entscheidet allein der Partnerpfad mit vorab festgelegten Regeln. Leer, nur 0, nur 1 und doppelt bilden die vollständige Bilanz. Der Score S ist die Differenz der beiden Einzelhäufigkeiten geteilt durch alle geeigneten B−. Im symmetrischen Modell ist der Betrag seines Erwartungswertes an den Extrema (1 − b) q<sub>B</sub> T · 0,95.</p>
<p>Bei T = 20 % und festem N = 90 000 je Stellung ergibt das gerundete Rechenbeispiel 108 zu 5 und umgekehrt. Für W = (S<sub>hell</sub> − S<sub>dunkel</sub>)/2 folgt 0,001144 mit Intervall [0,000582, 0,001710]. Die ältere 99-%-Familie umfasst zwölf Randwahrscheinlichkeiten unter unabhängigen, identisch verteilten Versuchen je Stellung. Das ist eine Planungsrechnung.</p>
<h2>Ergänzender Test für zwei Richtungen</h2><p>Je 100 zufällig geordnete Paare vergleichen Z0° mit Z180° und Y270° mit Y90°. Verglichen wird hier die rohe Differenz n₀ − n₁ je gleich langem Fenster. Unter der scharfen Nullhypothese mit unabhängiger, fairer Zuteilung und ohne Nachwirkung sind die Vorzeichen nach Ausschluss von Gleichständen fair. Bei 100 gültigen Vorzeichen genügen 65 Gewinne für einseitig α = 0,002. Für weniger Vorzeichen wird die Schwelle neu berechnet.</p>'''+
table('''T|Gleichstand|Teststärke je Richtung|Beide¹
1 %|83,90 %|21,58 %|≥ 0 %
2 %|75,60 %|79,15 %|≥ 58,30 %
3 %|68,15 %|98,13 %|≥ 96,26 %
5 %|55,49 %|99,997 %|≥ 99,994 %''','nums')+
'''<p class="cap">¹ Untergrenze durch Vereinigungsabschätzung. Unabhängige Poisson-Partner mit Mittel 900 je Block, gespiegelte Portwahrscheinlichkeiten, kein Ausfall. Die Summe über die Zahl der Einzelereignisse endet bei 128. Die ausgelassene Masse je Paar liegt in diesem Modell unter 10⁻⁷⁰.</p>'''+
box('Was damit noch offen bleibt','1 500 Blöcke enthalten 135 s Signalzeit. Mit Randfenstern sind es mindestens 151,5 s vor Bewegungen und Einschwingen. Die zwei Richtungstests decken weder die Mischkontrolle noch die Solltoleranzen ab. Für Pilot, Haupt- und Zusatztests ist vor Bestätigung ein gemeinsames Fehlerbudget festzulegen.'))
def costs():
    fields=[]
    for it in items:
        val=it['catalogue_per_unit']
        fields.append(f"""<label class="bomrow"><span>{it['qty']} × {it['component']}</span><input class="price" data-n="{it['qty']}" value="{val if val!=None else ''}" min="0" max="100000000" step="0.01" type="number" inputmode="decimal" placeholder="offen"></label>""")
    return '''<div class="live"><h2>Eigene Angebote eintragen</h2><small>Je Stück oder Satz im selben Währungsbezug. Ein leeres Feld bleibt offen. Eingaben bleiben auf diesem Gerät bis zum Neuladen. Der Rechner übermittelt keine Daten.</small><details><summary>19 Preispositionen öffnen</summary>'''+''.join(fields)+'''<button type="button" id="reset">Katalogbeispiele wiederherstellen</button></details><div class="readouts" aria-live="polite" id="subtotal"></div><small>Steuern, Versand, Arbeit und Grundplattform bleiben separat.</small></div>'''
page('Stückliste','Was sich heute beziffern lässt','Für neun Optiken liegen öffentlich indexierte Katalogpreise vor. Die 19 Positionen des Zusatzmoduls umfassen ausserdem Mechanik, Diagnose und Pilot. Alle Positionen bleiben auf HOLD.',
table('''Funktion|Menge|Preis je Stück|Teilbetrag
Wprep, Wθ, Wmix, Wa|4|369 $|1 476 $
Q+, Q−, Qa|3|369 $|1 107 $
POL und PBS|2|449 $|898 $
Bezifferte Teilmenge|9| |3 481 $''','nums')+
'''<p>Beschaffungskandidaten für die Rechnung sind die 810-nm-Platten WPA03-H-810 und WPA03-Q-810 mit 15 mm Nenndurchmesser sowie zwei Würfel PBS0012-405/810 mit 12,7 mm Kantenlänge. Im Vergleich zur Vierplattenfolge entfällt rechnerisch eine Halbwellplatte zu 369 $ und eine Halterposition.</p>'''+
table('''Weitere Gruppe|Offene Positionen und Stückzahlen
Strahlführung|2 gepaarte Versetzer, 3 Signalkoppler, 2 Ausgangsleitungen
Mechanik|4 verstellbare und 3 fixierbare Winkelhalter, 1 Trägersatz samt Gehäuse
Wegnachweis|1 Diagnosemaske, 1 Satz für Orts- und Leistungsmessung
Pilot|1 Abgriff, 1 Kopplersatz mit Leitung, 1 Quelle mit Eingangswahl, 1 Analyseoptik, 4 lineare Empfänger
Betrieb|Je 1 Satz für Sperren, Steuerung und unabhängige Referenzmessungen''')+
costs()+
box('Eine Offerte für das Gesamtsystem steht aus','Das Katalogzeichen $ ist unverändert übernommen. Währungsbestätigung, Versand, Abgaben, Arbeitszeit und Grundplattform fehlen. Die 16 fehlenden Einzelpreise sind als unbekannt markiert. Es wurde nichts bestellt oder angefragt.')+
f'''<p class="cap">Katalogabgleich vom 23.12.2026 · <a href="{items[0]['source']}">Wellenplatten</a> · <a href="{items[2]['source']}">Polarisationswürfel</a> · <a href="{items[3]['source']}">4-mm-Versetzer PDC1040</a>. Für den Versetzer wurde kein Preis eingesetzt. Angaben zu Nennmassen und Wellenlängen ersetzen keine Qualifikation. Die Einzelanforderungen stehen in <code>Stueckliste.json</code>.</p>''')
page('Prüfentscheid','Was als Nächstes freigegeben werden kann','Vier A4-Schablonen im Paket ermöglichen eine Stellprobe im Massstab 1:1. Die nächste Prüfung vergleicht die belegten Flächen mit realen Halterzeichnungen.',
table('''Stufe|Nachweis vor dem Übergang|Status
1 · Träger|Halterumrisse, Bohrbild, Höhen, Motorwege, Anschlussraum und Abschlüsse mit realen Zeichnungen oder Lehren prüfen.|OFFEN
2 · Ortsprobe|Mit freigegebenem Referenzlicht beide Zentren, Polarisation, Maskenkontrast, drei Ausgangsorte und fehlende Leistung messen.|NOT_RUN
3 · Phase|Positive Verzögerung und Null extern belegen. Beide Quadraturen, Signalübertrag und Drift unter Umschaltung prüfen.|NOT_RUN
4 · Referenz|Quelle, Schutz, Detektoren, Zeitmarken, vollständiges Replay und unabhängigen CHSH-Lauf abnehmen.|NOT_RUN
5 · Bestätigung|Kalibrierläufe abschliessen. Mischgewichte, Effekte, Toleranzen, Zufallsplan, Abbruchregeln und Hashwerte vorab festschreiben.|NOT_READY''')+
'''<h2>Die Mischung muss nach der Auswahl stimmen</h2><p>Für H liefern ±22,5° bei gleicher Gewichtung I/2. Im Allgemeinen wirkt diese Mischung auf den Bloch-Vektor als (x,y,z) → (0,−y,0). Ein zirkularer Rest bleibt bestehen. Die Vorzeichen müssen unabhängig von den Resultaten gewählt und ihre tatsächlichen Durchlässe getrennt geprüft werden. Eine identische Zahl von Blöcken garantiert noch keine gleiche Gewichtung.</p>'''+
box('Prüfung ohne Netz oder Geräte','Das Paket enthält die Ursprungseingaben, Winkel, Modellrechnungen und Prüfprotokolle. Im Paketordner startet <code>python3 -IBS verify.py</code> die Kontrolle mit Python 3.12. Die PDF-Datei ist über SHA-256 gebunden. Der Prüfer erzeugt die HTML-Fassung im Speicher erneut.')+
f'''<p class="cap"><a href="{prev}">X6-QGC-01 · MTP-P0 · Stand b30d5e5</a> · <a href="{prev}p0_math/Achsen.md">Achsenkonvention</a> · <a href="https://doi.org/10.1038/srep33475">Versetzer in der Interferometrie</a> · <a href="https://doi.org/10.1143/APEX.1.072502">Phasensteuerung mit drei Platten</a> · <a href="https://doi.org/10.1038/s41534-018-0087-x">Phasendrift</a>.</p>
<p class="cap">Exakte Herleitung im Mathematikanhang, Winkel- und Störtests in <code>Optik.txt</code>, Geometrie und Regelung in den Fachanhängen. Die Rechnungen stammen aus derselben Projektprüfung. Eine externe Replikation steht aus. MTP-P1 und die Abbildung von X6-Historien bleiben offen.</p>''')
def document():
    return f"""<!doctype html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>X6-QGC-02 · Zwei Wege hinter einer Faser</title><style>{(root/'layout.css').read_text()}</style></head><body><main>{''.join(pages)}</main><script>{(root/'rechner.js').read_text()}</script></body></html>\n"""
if __name__=='__main__':sys.stdout.write(document())
