# Statischer Codeaudit vor den wissenschaftlichen Erstläufen

Stand: 9. Dezember 2026. Der Theorieaudit hat die Programme und den
Prüfplan gelesen, aber keine Originalpolynome konstruiert und keine
wissenschaftlichen Boxintervalle bewertet.

## Geprüfter finaler Stand

| Datei | SHA-256 |
| --- | --- |
| `Pruefplan.md` | `f0c3ec2182dc54cfbd72bf3c4a879818769ba2274ea32aaf39e51d9fabcb5737` |
| `hauptrechnung.py` | `d247260944542beeeff1da12b5242ba19e0a1e2c343e0464a2014590fca699cd` |
| `audit_unabhaengig/unabhaengig_pruefen.py` | `a454a2609a47e6aaf1018a8c2afe4bf98e4ac445a640a9089c32ad6014c8144c` |
| `integration_pruefen.py` | `d8bf8e284475cd310055b8040347dc6bc0a017a065e71882d758625aaa964870` |
| `lauf_protokoll.py` | `d1a285e13251e69242863c5b1128130933d1e00c2a2991beb820e4bf2fd0f0da` |

**Statisches Ergebnis: PASS.** Die vorgesehenen Algorithmen und Schlussregeln
setzen den unveränderten Anschlussvertrag korrekt um. Die tatsächliche
Ausführung und die vollständigen Ergebnisvergleiche stehen bei diesem
Audit noch aus. Der Start ist erst nach dem gemeinsamen Plansiegel zulässig.

## Haupt- und Gegenkonstruktion

Die beiden ursprünglichen G-Zeilen werden mit vorgegebenen Indizes und
beiden gespeicherten Labelfeldern verglichen. Die volle aktive Variablen-
Folge wird lexikographisch sortiert, mit 46 bzw. 48 Slots. Quellexponenten
werden in vollständige Vektoren übertragen. Unbekannte und pbar-Variablen
werden zurückgewiesen.

Die Hauptdivision entspricht der Monomregel des Vertrags: c·m·y4^e
liefert c·m·y5^e an R sowie die e Quotientterme
c·m·y4^(e−1−k)·y5^k. Vorhandene y5-Exponenten werden korrekt addiert.
Addition und Nullbereinigung erfolgen mit Fraction. S/H, beide
Rückidentitäten, H=Aδ45+R, Restsubstitution und y4-Freiheit werden exakt
geprüft. Die vollständigen F4/F5/S/H/A/R-Termlisten bleiben gespeichert.

Der Gegenprüfer importiert nur Standardbibliotheken, keinen Hauptcode und
keinen historischen Rechenkern. Seine sparse monische Langdivision
entfernt einen Term mit maximalem y4-Grad, fügt dessen Quotientterm und
einen um eine y4-Potenz verminderten y5-Term hinzu. Der Grad nimmt endlich
ab; variable Nenner entstehen nicht. Alle sechs Identitäten werden
zusätzlich koeffizientenweise gespeichert. Die Restsubstitution ist eine
algebraische Prüfung, keine Einschränkung der Boxen.

Beide Programme prüfen ihre Originalquellen. Der Gegenprüfer kontrolliert
das Quellmanifest, die sieben Vertragspins und die gemeinsamen Plan-/
Symbolversiegelungen mit einem getrennten Siegelparser. Die pbar-Freiheit
wird aus den gelesenen Termen geprüft; der y4-freie Rest wird nicht nur
durch ein beschreibendes Ergebnisfeld behauptet.

Die Budgetklassen beobachten jeden expliziten resultierenden Polynom-
Dictionary-Stand nach einem Monombeitrag. Der Hauptcode bereinigt einen
Nullwert vor dem Einfügen; ein zusätzlicher Container mit diesem Nullwert
entsteht dort nicht. Die Grenzen sind 200000 explizite Monome und 240
Sekunden je Ordnung, mit monotoner Prüfung und hartem Betriebssystemalarm.
Dies ist kein formaler Beweis über den Gesamtspeicher des Prozesses.

## Boxen, Rechenreihenfolge und Spuren

Für jeden Fall werden vollständiger final_state, beide historische
Zustandshashfelder und Originalslots verglichen. Aktive Koordinaten werden
mit den zugehörigen Quellintervallen verglichen. Der Gegenprüfer prüft
darüber hinaus Zustandsdimensionen, alle Koordinatenintervalle,
Variablenintervallhash, gehaltene Werte und vier Nullgewichte. Diese
Kontrollen erzeugen keine neue stationäre Box.

Die rationale Intervallarithmetik ist korrekt: Vier Endpunktprodukte,
monotone ungerade Potenzen, gerade Potenzen mit Untergrenze null bei
enthaltenem Nullpunkt, danach Intervallsummen. Negative Koeffizienten
werden über ihr skalares Startintervall korrekt berücksichtigt.

Variablen-, Monom- und Fallfolge sind fest. Je Fall wird A vor R bewertet.
Das Nullpolynom liefert einen vorgesehenen [0,0]-Datensatz mit leerer
Spur. Beide Programme speichern sämtliche Quell-, Potenz-, Produkt-,
Monom- und Summenintervalle. Die Intervallphase liest die zuvor gebundene
Symbolik und konstruiert keine neue symbolische Alternative.

## Vollvergleich und Klassifikation

Der Symbolvergleich vergleicht alle sechs vollständigen Termlisten und
ihre Variablen-/Zeilenabbildungen. Der Intervallvergleich vergleicht alle
Polynomspuren pro Fall, nicht nur Endintervalle, sowie Zustandshashes und
Variablenfolge. Die Zähler gespeicherter Intervallvorkommen sind keine
zusätzlichen wissenschaftlichen Fälle.

Die Klassifikation liest die sechs archivierten Faktorintervalle und
prüft die Nullfreiheit der fünf übrigen Faktoren. Sie benutzt ausschliesslich
die vertraglichen Schlussregeln. Ein stationärer Nullminor erhält
Rangstatus OPEN. Ein nullfreier Rest führt nur ohne die definierten
Existenz-/Delta-Widersprüche zu Rang sechs. Unentschiedene Fälle bleiben OPEN.

Insbesondere sind A≡0 oder A=[0,0] gemeinsam mit nullfreiem R
NOT_CERTIFIED. Ein Delta-Nullschluss darf keinem übernommenen nullfreien
Delta-Intervall widersprechen; ein Nichtnullschluss darf keinem [0,0]-Delta
widersprechen. Der Code bildet kein neues Aδ45+R-, H- oder Zeugenintervall.
A/R-Intervalle bleiben Einschliessungen und werden nicht als exakte
Wertebereiche ausgegeben. Geerbte Existenz und M-Regularität bleiben
getrennte Herkunftsgates.

## Protokoll und vorab korrigierter Punkt

Die erste Durchsicht fand eine Protokollhärtung: Die Hauptimplementierung
verweigerte ein bestehendes Erstlaufziel erst beim Schreiben nach der
Rechnung. Vor dem Freeze wurde dies korrigiert. Jetzt prüfen Haupt-,
Gegen- und Integrationsprogramm vor der Rechnung, dass das Erstlaufziel
neu ist. Ein Wiederaufruf erzeugt damit keine zusätzliche wissenschaftliche
Rechnung vor dem Schreibfehler.

Der Beobachter führt den Kindprozess tatsächlich aus. Er speichert UTC-
Zeiten, gemessene Dauer, Exitcode, Timeoutflag, komplette Standard-/
Fehlerausgaben und deren Hashes. Ein Timeout ist kein PASS. Vorhandene
Prozessbelege werden nicht überschrieben. Lesende `--check`-Replays
vergleichen kanonische Ergebnisbytes ohne Ergebnisdateien zu schreiben.

Die synthetischen Gegenkontrollen wurden gelesen: bekannte Identitäten,
Nullpolynome, Intervallpotenzen und Vorzeichen sowie absichtlich ungültige
Daten, Monom- und Zeitbudgetüberschreitungen. Sie laden keine Original-
quellen. Ihre tatsächlichen Prozessbelege sind vom statischen Audit
getrennt. Es wird keine externe Replikation oder formale Beweisassistenz
behauptet.

**Keine weiteren notwendigen Codekorrekturen aus dieser Durchsicht.**
Nach Erfüllung der gemeinsamen Siegel- und Herkunftsgates kann der
vorab festgelegte wissenschaftliche Lauf starten.
