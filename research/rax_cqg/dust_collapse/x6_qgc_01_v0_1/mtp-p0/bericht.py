from pathlib import Path
import math,sys,importlib.util
root=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('spec',root/'spektrum.py')
sp=importlib.util.module_from_spec(s)
s.loader.exec_module(sp)
pages=[]
git='https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/abf32491189fb07e89c931d1f894222c098c6ca4/'
lab=git+'experiments/photonic-two-qubit/'
def page(name,title,sub,body):
    n=len(pages)+1
    pages.append(f"""<section id="s{n}"><header><b>X6-QGC-01</b><span>MTP-P0 &nbsp; / &nbsp; {name}</span><b>{n:02d}</b></header><article>
    <h1>{title}</h1><p class="intro">{sub}</p>{body}</article>
    <footer><a href="#s1">X6 · Spectral Astrolabium</a><span>23.12.2026 &nbsp; / &nbsp; P3 HOLD</span></footer></section>""")
def table(z,cls=''):
    def row(x,t):return '<tr>'+''.join(f'<{t}>{v}</{t}>' for v in x.split('|'))+'</tr>'
    h,*b=z.strip().splitlines()
    return f'<div class="scroll"><table class="{cls}"><thead>'+row(h,'th')+'</thead><tbody>'+''.join(row(r,'td') for r in b)+'</tbody></table></div>'
def box(head,desc):return '<aside><b>'+head+'</b><div>'+desc+'</div></aside>'
def equation(t):return '<div class="eq">'+t+'</div>'
def svg():
    return """<svg viewBox="0 0 692 231" role="img" aria-label="Ein Faseranschluss A plus, ein neuer Teiler, zwei Wege, ein Mischer und wahlweise eine weitere Analyse. Beide B-Ausgänge gehen getrennt zur Zeitmessung.">
    <rect width="692" height="231" rx="13" fill="#0e273b"/>
    <g font-family="Arial,sans-serif" font-size="14" fill="#b1d2da" text-anchor="middle">
    <g fill="#7fdfcf" font-size="13" letter-spacing="1"><text x="69" y="26">QPS-01</text><text x="341" y="26">QPU-01 · ENTWURF</text><text x="630" y="26">QDM-01</text></g>
    <path d="M136 13V217M568 13V217" stroke="#486174" stroke-dasharray="4,4"/>
    <path d="M34 74H192M192 74H525M192 120H525M525 74H633M525 120H633" stroke="#63dfcf" stroke-width="3" fill="none"/>
    <path d="M36 169H632M36 200H632" stroke="#f5ba63" stroke-width="2"/>
    <g fill="#173c52" stroke="#7ee1d7" stroke-width="1.5">
    <rect x="170" y="57" width="50" height="81" rx="7"/><rect x="296" y="104" width="54" height="32" rx="6"/>
    <rect x="387" y="57" width="50" height="81" rx="7"/><rect x="470" y="57" width="79" height="81" rx="7"/></g>
    <g font-size="16" fill="white"><text x="80" y="62">FC_A+</text><text x="194" y="102">C₀</text><text x="322" y="126">D</text><text x="412" y="102">C₁</text><text x="509" y="91">Z oder</text><text x="509" y="111">X / Y</text>
    <text x="270" y="62">Weg 0</text><text x="258" y="107">Weg 1</text><text x="83" y="159">B+</text><text x="83" y="192">B−</text></g>
    <g fill="#63dfcf"><circle cx="633" cy="74" r="5"/><circle cx="633" cy="120" r="5"/></g>
    <g fill="#f5ba63"><circle cx="633" cy="169" r="5"/><circle cx="633" cy="200" r="5"/></g>
    <g fill="#fff" font-size="16"><text x="655" y="79">0</text><text x="655" y="125">1</text><text x="655" y="174">2</text><text x="655" y="205">3</text></g>
    </g></svg>"""
page('Entscheidung','Ein Eingang, zwei Wege','Für einen räumlichen MTP-P0-Versuch empfehlen wir den Eingang FC_A+. Zuerst lässt sich der geplante Aufbau ohne Umbau für einen Polarisationstest nutzen.',svg()+"""
<p class="cap">Funktionsschema für den Pfadversuch. A liefert das Signal, B den Zeitbezug. C₀ erzeugt die Wege, C₁ führt sie zusammen. Die Messbasis wird erst danach gewählt. Interne IDs, keine Masszeichnung.</p>"""+
table("""Stufe|Was wir prüfen können|Was dafür fehlt
01 · Polarisation|Fünf Sollwerte, Mischung und das Vorzeichen der Y-Messung|Qualifizierte Quelle, lokaler Achsenbezug und Rohzeitstempel
02 · Pfade|Zwei räumliche Moden eines Photons mit vier Zeitkanälen insgesamt|Abnehmbares Modul mit Teilung, Phase, Rekombination und Auslese
03 · Bestätigung|Abweichungen von einem vorab festgelegten Messmodell|Unabhängige Kalibrierung, festgelegte Grenzen und neue Messdaten""")+
box('Entscheid zum Aufbau','Den ersten Pfadteiler hinter eine einzelne A-Faser setzen. Damit entfällt die relative Phasendrift zweier langer Zuleitungen. Einen integrierten Prozessor, sechs Signalausgänge oder Kryotechnik braucht dieser Versuch nicht.')+
"""<p><strong>Stand der Prüfung</strong> · Drei unabhängige Teilprüfungen zu Optik, Einbau und Auslese sowie eine gemeinsame Rechenkontrolle. Quellenstand <code>abf3249</code>. Hardware <strong>NOT_RUN</strong>, Integration <strong>NOT_READY</strong>, CHSH <strong>NOT_RUN</strong>. Keine Labor- oder Fertigungsfreigabe.</p>
<nav><a href="#s2">Bestand</a><a href="#s3">Polarisation</a><a href="#s4">Pfade</a><a href="#s5">Rechner</a><a href="#s7">Messplan</a><a href="#s9">Abnahme</a></nav>""")
page('Bestandsprüfung','Was der Optikplan hergibt','Der Plan beschreibt die erforderlichen vier Analysekanäle. Für keine der 83 Beschaffungspositionen liegt im geprüften Verzeichnis eine vollständige Verifikation vor.',table("""Bereich|Projektstand|Folge für P0
Quelle|405 nm, Typ-II-ppKTP, 10 mm im Sagnac. Ziel ist das Singulett um 810 nm.|Echte Achsen, Spektren, Hintergrund, Mehrpaare und Stabilität messen.
Analyse|A mit QA → HA → PA, B mit QB → HB → PB. Q und H bezeichnen Viertel- und Halbwellenplatten.|QA und QB sind manuell vorgesehen. Nur HA und HB haben geplante motorisierte Rückmeldung.
Fasern|Vier getrennte 2-m-Einmodenfasern mit FC/PC sind OPEN. Asphären und Fünfachsaufnahmen sind HOLD.|Stecker, Polarisation, Transmission und Rückwege vom Modul zu DET-0/1 bleiben offen.
Messung|Vier Si-Kanäle vorgesehen. Die Stückliste führt 32 OPEN und 51 HOLD.|Fertigungsstand, Einbau und Kalibrierung vor Ort separat belegen.""")+
"""<h2>Der mechanische Engpass</h2>
<p>Auf 800 × 600 mm liegen 35 nominelle optische Punkte bei 75 mm Strahlhöhe. Der Abstand von PA zu beiden A-Kopplungen beträgt geometrisch je 74,444 mm. Gleich lange Zeichnungslinien garantieren weder gleiche Gruppenlaufzeit noch gleiche Phase.</p>
<p>Der ältere Optikplan rechnet mit Brennweiten 160/5 mm. Das spätere Layout untersucht 250/8 mm. Die Kopplungs- und Ratenannahmen müssen für die tatsächliche Abbildung neu gerechnet werden. Zentrierte H01-Sockel an O04 und DM überschneiden sich im Szenario um 2,788 mm.</p>
<h2>Warum eine dritte Platte in A warten kann</h2>
<p>Die 50 mm zwischen HA und PA reichen bei drei 26-mm-Platzhaltern für zwei erforderliche Abstände von je 26 mm nicht aus. Eine Neuverteilung von FA bis PA über 150 mm ergäbe viermal 37,5 mm. Bei 35 mm Breite blieben je 2,5 mm, bei 50 mm tritt eine Kollision auf. Reale Halter, Antriebe, Kabel und Freistrahl sind separat zu prüfen.</p>"""+
box('Folgerung','Zuerst die unveränderte Plattenfolge prüfen. Das Pfadmodul ausserhalb des geplanten Tisches vorsehen. Seine Abmessungen und die optischen Schnittstellen bleiben bis zur Vermessung offen.'))
page('Vorversuch','Vier Platten, kein Umsetzen','Die vorhandene Reihenfolge kann die P0-Zielzustände nachbilden. Ein anderer Eingang zeigt sofort, wo diese Analogie endet.',
"""<p>Als Idealzustand setzen wir (|HV⟩ − |VH⟩)/√2 an. QB = 45° und HB = 0° wählen am Partnerport B− bedingt |+i⟩ in A. Am Port B+ entsteht der orthogonale Zustand. Die Zuordnung erfolgt über Zeitstempel. Sie setzt kein aktives Auslösen vor Ankunft des Signals voraus.</p>"""+
equation('QA = 45° − φ/2 &nbsp; · &nbsp; HA = 0° für Z &nbsp; · &nbsp; HA = +22,5° für logisches Y')+
table("""φ|QA|p₀ bei Z|⟨Y⟩|p₀ bei Z für I/2
0°|45°|1,000000|0|0,5
45°|22,5°|0,853553|−0,707107|0,5
90°|0°|0,500000|−1|0,5
135°|−22,5°|0,146447|−0,707107|0,5
180°|−45°|0,000000|0|0,5""","nums")+
"""<p>HA misst getrennt in zwei Teilstichproben. Für die Mischung bei festem QB zwischen HB = 0° und 45° wechseln. Beide B−-Teilensembles mit vorab gleichem Gewicht ansetzen. Die Zusammensetzung nach Selektion prüfen. B+ separat behalten. Das Addieren idealer Kurven ist keine gemessene Mischkontrolle.</p>
<h2>Ein Gegenversuch mit horizontalem Eingang</h2>
<p>QB = HB = 0° wählt bei B− den horizontalen Zustand. Bei φ = 90° und HA = 0° lässt QA = 0° ihn unverändert. Es folgt p₀ = 1. Die geforderte Operation H D(φ) ergibt ½. Auch ein fester Wechsel von Ein- und Ausgangsbasis rettet die ganze Familie nicht. Der Spurtest steht in <code>p0_math/Achsen.md</code>.</p>"""+
box('Zweite Möglichkeit bei späterem Umbau','HB hinter HA nach A versetzen. QB = QA = 45°, HA = φ/4. HB analysiert Z bei 0° und Y bei −22,5°. Im festen Phasenrahmen F gilt bis auf globale Phase W(φ/4) Q(45°) = F Uφ F† für beide Eingangsspalten. Das Minuszeichen bei HB gilt nur hier. Auch dieser Aufbau kodiert in Polarisation.')+
"""<p class="cap">Alle Winkel sind lokale ideale Achsen. Drehsinn, Reflexionen, Nullstellungen und Retardanz müssen unabhängig bestimmt werden. Keine Motorbefehle.</p>""")
page('Pfadmodul','Der Anschluss an FC_A+','Im bevorzugten Aufbau entstehen beide Wege hinter derselben Faser. Die beiden Partnerkanäle bleiben getrennt. Der Umbau betrifft nur die Signalführung vor den Detektoren.',
"""<h2>01 &nbsp; Ein Photon auswählen</h2>
<p>Im Idealmodell stehen alle vier Platten auf 0°. B− wählt H in A. PA übergibt H an FC_A+. Der ungenutzte A−-Strahl bleibt ausserhalb des Messmoduls und muss sicher abgeschlossen sein. B+ kündigt im idealen Einpaarfall V und damit Vakuum im gewählten Eingang an. Unerwartete B+-Koinzidenzen sind eine Diagnose für Übersprechen, Mehrpaare oder fehlerhafte Präparation.</p>
<h2>02 &nbsp; Zwei Wege erzeugen und mischen</h2>
<p>Für einen symmetrischen Koppler verwenden wir C = F H F mit F = D(π/2), D(t) = diag(1, exp(it)) und reellem Hadamard H. C hat die Zeilen (1, i)/√2 und (i, 1)/√2. Ein zusätzlicher erster Koppler C₀ mit Phasenausgleich F† präpariert |+⟩ aus |0⟩. Am zweiten Eingang liegt Vakuum.</p>"""+
equation('F† C |0⟩ = |+⟩ &nbsp; &nbsp; &nbsp; C D(φ − π) C |0⟩ = F Uφ |+⟩')+
"""<p>Die kombinierte Phase φ − π enthält den Präparations- und den Rekombinationsausgleich. Eine separat bestimmte statische Restphase χ ist zusätzlich abzuziehen. Für I/2 braucht es eine unabhängig kontrollierte, verdeckte Wahl 0 oder π vor der Testoperation mit gleichem Gewicht. Eine Verstellung der Sollphase allein kann die Kontrolle vortäuschen.</p>
<h2>03 &nbsp; Den Ausgang unabhängig analysieren</h2>
<p>Der Rahmen F bleibt am Ausgang erhalten. Für Z beide Ausgänge direkt zu DET-0 und DET-1 führen. Für Y oder X eine unabhängige relative Phase δ und anschliessend einen weiteren symmetrischen Koppler verwenden. Der wirksame Operator ist Y sin δ − X cos δ. Y verlangt δ = 90°, X verlangt 180°. Z erfordert einen echten Bypass oder eine qualifizierte Identität.</p>"""+
box('Was neu hinzukommt','Zwei ausgeglichene Koppler für Präparation und Operation, eine unabhängige Mischpräparation, eine kontrollierte Phase mit Referenz, ein umgehbarer Ausgangsanalysator und zwei Rückleitungen. Die tatsächlichen komplexen Portphasen, Verluste und Polarisationen entscheiden über die Umsetzung. Die gleichzeitige Überwachung von A− neben beiden B-Ports und beiden Modulausgängen bräuchte einen fünften Kanal.'))
page('Gegenproben','Was eine perfekte Kurve verbirgt','Im Pluszustand ergibt Uφ = H D(φ) den logischen Blochvektor (0, −sin φ, cos φ). Wer allein p₀ = (1 + cos φ)/2 misst, kann vier sehr verschiedene Ausgänge verwechseln.',
"""<div class="live"><div class="controls"><label>Modell<select id="model"><option>Ideal</option><option>Phasenumkehr</option><option>Ausgang dephasiert</option><option>Ausgang um 90° gedreht</option><option>Mischung I/2</option></select></label><label>Phase <strong id="degrees">90°</strong><input type="range" id="angle" min="0" max="360" step="1" value="90"></label></div>
<div class="controls"><label>Effizienz 0 <strong id="e0out">100 %</strong><input type="range" id="e0" min="0" max="100" value="100"></label><label>Effizienz 1 <strong id="e1out">100 %</strong><input type="range" id="e1" min="0" max="100" value="100"></label></div>
<div id="result" aria-live="polite"></div><button id="demo">20 % / 80 % prüfen</button> <button id="reset">Zurücksetzen</button><p class="cap">Ein Photon pro zugelassenem Versuch. Nur Ausgangsverlust, keine Dunkel- oder Doppelklicks. Interaktives Idealmodell ohne Gerät.</p></div>"""+
table("""Plus bei φ = 90°|p₀ bei Z|⟨Y⟩|⟨X⟩|Reinheit
Ideale Operation|½|−1|0|1
Umgekehrte Phase|½|+1|0|1
Ausgang in Z dephasiert|½|0|0|½
Zusätzliche Ausgangsphase +90°|½|0|+1|1""","nums")+
"""<h2>Die X-Messung beseitigt eine konkrete Verwechslung</h2>
<p>Die letzten beiden Zeilen stimmen in Z und Y sogar für den gesamten Plus-Scan überein. Die zusätzliche Viertelphase dreht den Vektor auf (sin φ, 0, cos φ). Dephasierung lässt nur (0, 0, cos φ) stehen. Mit X bei 90° und 270° lassen sich diese Beispiele trennen. Eine allgemeine Prozessrekonstruktion braucht weitere Eingänge.</p>
<h2>Ein erfolgreicher Test ganz ohne veränderliches Gerät in A</h2>
<p>Im Polarisationsversuch lassen sich QA und QB bei 45° festhalten. Variation allein von HB = φ/4 in B erzeugt bei B− nach QA den Vektor (sin φ, 0, cos φ). HA bei 0° beziehungsweise −22,5° liefert alle geforderten Z- und Y-Werte. Eine zufällige Zusatzdrehung von HB um 45° erzeugt deren Mischkontrolle. A führt dabei keine phasenabhängige Operation aus.</p>"""+
box('Gegenmassnahme','Präparation, Prüfling und Analyse funktional trennen. Die Daten von B und die Zustandswahl dürfen die Phase des Prüflings nicht vorgeben. Reale Achsen und Portbelegung einzeln mit einer unabhängigen Referenz prüfen. Zwei vertauschte Portpaare oder gemeinsame komplexe Konjugation können sich sonst gegenseitig verdecken.')+
"""<p>Ein klassisches Feld kann dieselbe Intensitätskurve erzeugen. Die Quelle separat am festen Teiler mit beiden Signaldetektoren auf bedingte Antikorrelation prüfen. Dazu müssen auch echte Doppeltreffer registrierbar sein.</p><p>Mit n gültigen Partnern, d Doppelklicks und a, b Belegungen inklusive Doppel ist α = nd/(ab). Eine obere Vertrauensgrenze unter 1 widerspricht einem klassischen Modell mit gemeinsamer Intensität, bedingt unabhängigen und monoton ansprechenden Detektoren. Bei a oder b gleich null entfällt der Test.</p>""")
def chart():
    def path(g):
        return ' '.join(('M' if i==0 else 'L')+'%.2f %.2f'%(53+i*5.88,24+136*(1-sp.gamma(i*.02,g,512))/.8) for i in range(101))
    return """<svg viewBox="0 0 690 206" role="img" aria-label="Spektraler Kontrast bei einem Laufzeitunterschied zwischen 0 und 2 ps, für drei Szenarien"><g font-family="Arial,sans-serif" font-size="14" fill="#29475b"><rect width="690" height="206" rx="10" fill="#f3f6f8"/>"""+''.join(f'<path d="M53 {24+34*i}H641" stroke="#d3dfe4"/><text x="13" y="{29+34*i}">{(1-i*.2):.1f}</text>' for i in range(5))+''.join(f'<text x="{53+147*i}" y="183" text-anchor="middle">{i*.5:.1f}</text>' for i in range(5))+''.join(f'<path fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="{d}" d="{path(g)}"/>' for g,c,d in [(0,'#526c92','6 4'),(.2,'#b15023','3 3'),(.1,'#00796e','none')])+"""<text x="65" y="151" fill="#00796e">g = 0,10</text><text x="150" y="151" fill="#526c92">0,00</text><text x="201" y="151" fill="#b15023">0,20</text><text x="348" y="200" text-anchor="middle">Laufzeitdifferenz in ps</text><text x="633" y="19" text-anchor="end">|γ| · Entwurfsrechnung</text></g></svg>"""
page('Laufzeit und Phase','Zwei Toleranzen für die Wege','Die spektrale Überlappung bestimmt die Hüllkurve. Die optische Phase entscheidet, an welchem Port das Photon erscheint. Ein elektronisches 2-ns-Fenster prüft keines von beidem.',chart()+
"""<p>Der Optikplan v0.2 setzt 0,10 nm Pumpbandbreite und 3 nm Filterbreite je Arm an. Wir rechnen für abgeglichene Spektren mit zusätzlicher Verzögerung nur in einem A-Weg. Der angenommene Gruppenindexüberschuss g ist keine Messung. Die Tabelle gibt den Vakuumwert c·|t| an.</p>"""+
table("""g|99 % Kontrast|95 % Kontrast|90 % Kontrast
0,00|50,92 µm|117,49 µm|172,97 µm
0,10|51,76 µm|119,58 µm|176,36 µm
0,20|42,96 µm|97,95 µm|141,99 µm""","nums")+
"""<p>Bei g = 0,10 sinkt |γ| bei 0,399 ps auf 0,95 und bei 1 ps auf 0,769. Die Werte sind keine Längentoleranzen für reale Fasern. Dispersion, Spektren und Polarisationsüberlappung müssen separat eingehen. Der zweidimensionale Originalcode und die reduzierte Integration weichen an den 30 geprüften Punkten um weniger als 1,1 · 10⁻¹¹ voneinander ab.</p>"""+
box('Zwei getrennte Beispiele bei 810 nm','Rein gaussförmiges Phasenrauschen reduziert die Sichtbarkeit um 1 % bei 18,28 nm effektivem optischem Wegfehler (RMS). Für höchstens einen Prozentpunkt statischen Fehler in p₀ über alle φ bleiben nur 2,58 nm Restfehler um den abgeglichenen Sollwert. Keiner dieser Werte ist eine gemessene Gerätespezifikation.')+
"""<p class="cap">Ein unabhängiges Phasensignal darf die Optik stabilisieren. Bestätigungsdaten dürfen weder die Sollkurve noch den Nullpunkt nachträglich optimieren.</p>""")
page('Zeitmarken','15 Einstellungen, vier Kanäle','Die zwei Signalausgänge belegen 0 und 1. B+ bleibt auf 2, B− auf 3. Im Geräteprofil entsprechen sie 1 bis 4. Der Plan mit 15 Zustands- und Basiswahlkombinationen ist ein Entwurf.',
table("""Kennung|Eingang|Basis|φ in Grad|p₀ ideal
0–4|Plus|Z|0, 45, 90, 135, 180|gemäss Seite 3
5–9|I/2|Z|0, 45, 90, 135, 180|je ½
10, 11|Plus, I/2|Y|90, 90|0, ½
12|Plus|Y|270|1
13, 14|Plus|X|90, 270|½, ½""")+
"""<h2>Die Zeitmarken jedes Ports erhalten</h2>
<p>In der synthetischen Prüfung zählen beide Signalports im geschlossenen Fenster von −1 000 bis +1 000 ps um B−. Vorher die vier unabhängig ermittelten Offsets einmal anwenden. Segmentränder und Partner mit sich überschneidenden Fenstern beider Vorzeichen gesondert bilanzieren. Jeden gültigen Partner als leer, nur 0, nur 1 oder doppelt erfassen. B+ durchläuft getrennt dieselbe Prüfung.</p>
<p>Auf dem geplanten 100-ps-Raster ergeben 61 900 und 62 000 ps einen Treffer, 60 000 und 63 900 ps einen Leerfall. Beide Paare belegen dieselben zwei festen 2-ns-Zählerfenster. Alle 400 diskreten Kombinationen dieser Nachbarfenster liefern denselben 244-Byte-Frame. Im relativen Test treffen 55, die übrigen 345 verfehlen ihn.</p>"""+
box('Ergebnis der Softwareprüfung','13 Stellungen im Grenztest mit 220 Klickdatensätzen, 48 Zeitprüfungen und 21 abgewiesenen Fehlerfällen. Die separate Übertragung aller 15 Stellungen besteht 60 Vierfeldervergleiche und sechs Negativtests. Sechs zusätzliche Einzelfaser-Szenarien prüfen den erwarteten leeren B+-Kontrollzweig.')+
"""<p>Das 24-Byte-Klickformat ist ein Zielformat. Native Aufzeichnung, verlustfreie Konvertierung, Überlaufkontrolle und Rücklesen sind vor dem Einsatz zu qualifizieren. Ein 80-Segment-CHSH-Ablauf deckt diesen Plan nicht ab. Bei 400 000 Klicks/s ergeben sich 9,6 MB/s vor Zusatzdaten.</p>""")
page('Statistik','Jeden gültigen Partner zählen','Für die primäre Auswertung bleiben Leer- und Doppelfälle im Nenner. Bei festem n sei S = (nur 0 − nur 1)/n. Das Vorzeichen jedes Kontrasts ist vor der Messung festgelegt.',
equation('W<sub>Z</sub> = (S₀ − S₄)/2 &nbsp; · &nbsp; W<sub>Y</sub> = (S₁₂ − S₁₀)/2 &nbsp; · &nbsp; W<sub>X</sub> = (S₁₃ − S₁₄)/2')+
"""<p class="cap">Die Indizes an S sind Einstellungsnummern von Seite 7. Alle Zeilen sind deterministische Softwaretests mit jeweils 1 000 B− je Einstellung.</p>"""+
table("""Synthetischer Einzelfaserfall|W<sub>Z</sub>|W<sub>Y</sub>|W<sub>X</sub>
Ideal|1|1|0
Phasenumkehr|1|−1|0
Ausgang dephasiert|1|0|0
Zusätzliche Viertelphase|1|0|1
Effizienzen 20 % und 80 %|0,5|0,5|0
Keine Überlappung vor C₁|0|0|0""","nums")+
"""<p>Bei wahrer 50:50-Teilung und 20 % beziehungsweise 80 % Effizienz sind 500 von 1 000 Fenstern leer. Unter den 500 Einzelklicks entfallen nur 100 auf Port 0. Die so beobachteten 20 % können eine falsche Modellasymmetrie vortäuschen. Stabile additive Portfehler fallen im Differenzkontrast weg. Drift und selektive Verluste bleiben relevant.</p>
<h2>Wie viele Partner wären nötig?</h2>
<p>Das ältere 160/5-mm-Szenario liefert 121,12 wahre Paare/s. Unter der Zusatzannahme hälftiger Aufteilung und 10 000 B−/s wären das vor Modulverlust etwa 0,00606 Signalpaare je Partner. Die geplante 250/8-mm-Abbildung hat keine bestätigte Rate.</p>"""+
box('Planungsbeispiel mit seltenen Klicks','Bei 12 hellen und 1 dunklen Einzelklick je 10 000 Partnern, in der zweiten Stellung vertauscht, ist W = 0,0011. Das simultane 99-%-Intervall reicht von −0,000824 bis 0,003125. Bei 120 und 10 je 100 000 reicht es von 0,000537 bis 0,001664. Das sind Rechenbeispiele, keine Messwerte oder verbindlichen Stichprobenzahlen.')+
"""<p class="cap">Zwölf marginale Klickanteile für drei Kontraste, feste unabhängige Versuche pro Einstellung. Die weiteren P0-Tests benötigen eine eigene oder gemeinsam aufgeteilte Fehlerwahrscheinlichkeit. Keine Signifikanzangabe bei unmodellierter Drift.</p>""")
page('Freigabe','Vom Tischplan zum ersten Lauf','Der nächste reale Schritt ist ein dokumentierter Abgleich von Bestand, Anschluss und Kalibrierbarkeit. Das Referenzsystem behält sein eigenes CHSH-Protokoll.',
table("""Schritt|Erforderlicher Nachweis|Entscheid heute
01 · Bestand|Seriennummern, tatsächliche Halter, Rückleitungen, Anschlüsse und vermessener Strahlplan. Fachkundige Laborfreigabe gemäss Projektprotokoll.|NOT_READY
02 · Elektronik|Elektrische Testpulse, alle sechs Zeitdifferenzen, Totzeit, Doppeltreffer, vollständiges Roharchiv, Drift und R00–R14.|NOT_RUN
03 · Quelle|Herald-Zuordnung, Spektren, Mehrpaare, Antikorrelation und Hintergrund. G0–G6 und CHSH separat nach Projektplan.|NOT_RUN
04 · Polarisation|Z und Y ohne Umbau, Mischkontrolle und H-Gegenprobe. Motorachsen und Handstellungen unabhängig protokollieren.|NOT_RUN
05 · Pfadmodul|Mit unabhängiger Referenz Aufteilung, Moden, Bypass, Phasen, Streulicht und Verluste prüfen. Klassische Kalibrierung getrennt ausweisen.|NOT_RUN
06 · Bestätigung|Kalibrierung und Plan extern zeitlich binden. Neue Daten aufnehmen, alle Bilanzen aus Rohdaten reproduzieren und Rückkehrtest der Referenz durchführen.|NOT_READY""")+
"""<h2>Wann ein Lauf entscheiden kann</h2>
<p>Je Stellung die vier erwarteten Feldanteile inklusive Verlust, Dunkelrate und Mehrpaaren mit Unsicherheiten vorab berechnen. Die zulässige Distanz zum Modell, Mindestkontraste für Z und Y sowie Äquivalenzgrenzen für X und Mischung aus unabhängiger Kalibrierung ableiten. Blockfolge vorab randomisieren und Handstellungen über mehrere Blöcke verteilen. Keine Wahl des besten Zeitfensters aus den Bestätigungsdaten.</p>"""+
box('Entscheidungsregel für den künftigen Plan','PASS nur bei vollständig erfüllten vorab definierten Grenzen. Gesicherte Verletzung ergibt FAIL, überlappende Unsicherheitsbereiche INCONCLUSIVE. Bei Protokollbruch, unklarer Portbelegung oder Datenverlust gilt INVALID. Ohne belastbare Grenzen bleibt der Lauf NOT_READY.')+
"""<p class="cap">Ein bestandener P0-Test würde den registrierten optischen Referenzversuch stützen. Eine Abbildung der X6-SCALE-Gewichte auf Quantenzustände und ein physikalischer Test von CST-DUST bleiben eigene Forschungsfragen.</p>""")
page('Technischer Anhang','Wann zwei Fasern sinnvoll sind','Der vorhandene Polarisationsstrahlteiler PA könnte den ersten Koppler ersetzen. Der Preis ist die Kontrolle zweier unabhängiger Übertragungswege ab PA.',
"""<p>QB = 45°, HB = 0° und B− wählen |+i⟩ in A. QA = HA = 0° wirken als F†. PA trennt die H- und V-Anteile auf FC_A+ und FC_A−. Beide Wege müssen vor jeder Signaldetektion zusammenlaufen. HB = 45° erzeugt am gleichen Partnerport die Gegenpräparation. Hier liefert B+ im Idealfall den orthogonalen Eingang, anders als beim Einzelfaseraufbau.</p>"""+
equation('C D(φ − χ − π/2) D(χ) = F H D(φ) = F Uφ')+
"""<p>Diese Reduktion gilt für abgeglichene Moden und eine bestimmbare Restphase χ. Bei orthogonaler Restpolarisation verschwindet der Kreuzterm. Frequenz- oder zeitabhängige Phasen dürfen nicht pauschal durch eine Zahl ersetzt werden. Für separierbare Beiträge mit Leistungsverhältnis r, restlichem Modenüberlapp m und unabhängigem gaussförmigem Phasenrauschen σ gilt idealisiert</p>"""+
equation('V = 2√r / (1 + r) · |γ(t)| · |m| · exp(−σ²/2)')+
"""<p>Bei korrelierten Beiträgen das komplexe Gesamtüberlappungsintegral verwenden. Den gleichen spektralen Effekt nur einmal einsetzen. Die Entscheidung für zwei Fasern setzt eine unabhängige Messung von V, χ und Drift über die gesamte Messzeit voraus.</p><p>Ein günstigeres Ergebnis bei der Zweifaserlösung wäre möglich, falls der entfallende erste Koppler mehr Verlust verursacht als der Modenabgleich. Dafür fehlen die Vergleichsdaten. Die Einzelfaserempfehlung priorisiert die kontrollierbare Phasenführung.</p>
<h2>Eine realistische Fehlerquelle im Vorversuch</h2>
<p>Die Zielwiederholbarkeit der Halbwellenplatten beträgt 0,1°. Setzt man als Beispiel an beiden H-Platten feste Winkelfehler von ±0,1° an, erreicht die grösste abgetastete Abweichung 0,698 Prozentpunkte. Mit Retardanzabweichungen von ±λ/100 an allen vier Platten ergeben sich 3,498 Prozentpunkte. Geprüft sind fünf Phasen, zwei Auslesen und 64 Vorzeichenkombinationen je Szenario.</p>"""+
box('Bedeutung der Grenzen','Die Stichprobe an den Ecken ist keine obere Fehlerschranke. Wiederholbarkeit ersetzt keine absolute Winkeleichung. Offene Q-Achsen, PBS-Leckage und ein vom Singulett abweichender Eingang können zusätzliche Fehler erzeugen.'))
page('Nachrechnung','Wie die Zahlen geprüft wurden','Das Offline-Paket enthält die Rechenwege, die unveränderten Eingaben, die Messplanvorlage und ein Verzeichnis der SHA-256-Prüfsummen.',
"""<h2>Spektrum</h2>
<p>Im angepassten Szenario des Optikplans seien u die Summenfrequenzabweichung und v die halbe Differenz in THz. Nur A wird verzögert. Der Phasenterm enthält (u/2 + v)t. Im Originalcode gilt daher <code>delay_ps=t</code> und <code>common_delay_ps=t/2</code>. Für die Breiten P und W von Pumpe und Filtern gilt σᵤ² = 1/[8 ln(2)(P⁻² + 1/(2W²))] und σᵥ² = W²/[16 ln(2)].</p>
<p>Für L = 10 mm, a = Lg/c, b = L(n<sub>gz</sub> − n<sub>gy</sub>)/c und die normierte sinc-Funktion hat sinc² die Dreiecksfunktion als Fouriertransformierte. Integration der beiden Gaussfunktionen liefert γ = I(t)/I(0). Die Integrationsvariable s läuft von −1 bis 1.</p>"""+
equation('I(t) = ∫ (1 − |s|) exp{−2π² [σᵤ² (t/2 + as)² + σᵥ² (t + bs)²]} ds')+
"""<p>Halbierung der Schrittweite in beiden Integrationshälften verändert die neun berechneten Laufzeitgrenzen um höchstens 7,1 · 10⁻¹⁰ ps. Das prüft die Numerik im Modell. Für die tatsächliche Quelle fehlen die Daten.</p>
<h2>Statistik und Reproduktion</h2>
<p>Für einen beobachteten Anteil x = k/n invertieren wir die binomiale Chernoff-Grenze n·D(x‖p) ≤ ln(24/0,01), mit D = x ln(x/p) + (1−x) ln((1−x)/(1−p)). Je zwölf Ober- und Untergrenzen decken die sechs Stellungen der drei Kontraste ab. Lineare Intervallrechnung ergibt Seite 8. Die 99 % beziehen sich nur auf diese Familie.</p><p>Für einen Indikator mit Wahrscheinlichkeit p ist das exponentielle Moment der Summe (1−p + p exp(t))ⁿ. Die Markov-Ungleichung mit positivem bzw. negativem t und Optimierung über t liefert die einseitige Schranke exp(−nD). Addition der 24 Fehleranteile erfordert keine Unabhängigkeit zwischen den beiden Ports.</p>
<p>Im entpackten Ordner <code>python3 -IBS verify.py</code> ausführen. Für die zusätzliche Kontrolle mit NumPy und SciPy dient <code>python3 -IB spektrum.py --original</code>.</p>
<h2>Quellen und Reichweite</h2>
<p class="sources"><a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/abf32491189fb07e89c931d1f894222c098c6ca4/experiments/photonic-two-qubit/">Photonikprojekt</a> · <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/abf32491189fb07e89c931d1f894222c098c6ca4/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/pruefung/">X6-QGC-01</a> · Stand abf3249. <a href="https://doi.org/10.1364/JOSAB.437808">Cai et al. (2022)</a> untersuchten eine 405/810-nm-Sagnac-Quelle. <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3826620/">Banaszek et al. (2013)</a> teilten ein angekündigtes Photon nach einer Einmodenfaser auf zwei Wege. Diese Versuche belegen die jeweiligen Prinzipien. Ihre Messwerte werden nicht auf X6 übertragen.</p>""")
style=(root/'layout.css').read_text()
js=(root/'rechner.js').read_text()
doc='<!DOCTYPE html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>X6-QGC-01 · MTP-P0 · Vom Polarisationsversuch zu zwei Pfaden</title><style>'+style+'</style></head><body><main>'+''.join(pages)+'</main><script>'+js+'</script></body></html>\n'
if __name__=='__main__':
    if '--test' in sys.argv:
        if (root/'X6_QGC_01_MTP_P0.html').read_text()!=doc: raise ValueError('HTML')
        print('PASS | Offline-Bericht')
    else:(root/'X6_QGC_01_MTP_P0.html').write_text(doc)
