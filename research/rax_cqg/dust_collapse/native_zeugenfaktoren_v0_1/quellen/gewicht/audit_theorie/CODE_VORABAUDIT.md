# Vorabaudit der Rechenprogramme und Serialisierung

**Status: PASS_CODE_AND_SCHEMA. Wissenschaftliche Erstläufe zu diesem
Auditzeitpunkt noch nicht ausgeführt.** Stand: 10. Dezember 2026.

Dieser getrennte Audit prüft `hauptrechnung.py`,
`audit_unabhaengig/unabhaengig_pruefen.py`, `integration_pruefen.py`
und `Serialisierung.md`. Die geprüften tatsächlichen Bytes sind im
JSON über SHA-256 gebunden. Laufbeobachtung, Paketbau und Berichtbau
benötigen ihren getrennten operativen Abschlusscheck; sie werden durch
dieses Kernrechenurteil nicht stillschweigend mitgeprüft.

## Algebra und getrennte Implementierungen

Beide Programme lesen genau die vertraglichen ursprünglichen
G-Flusszeilen. Sie halten die 46/48 Variablennamen, die beiden
Familien und die Originalnormierung fest. Die Auswertungen der neuen
Differenz, des y4-Exponententransports und der monischen w4-Division
folgen dem Vertrag. Beide Quellzeilen und alle acht neuen/geerbten
Polynomgegenstände F4/F5/H/T/δ_w/B/E/K werden vollständig kanonisch
gespeichert. K ist eine gelesene Quelle, keine neue K-Bewertung.

Die zwei Programme besitzen eigene rationale Polynomoperationen und
importieren einander nicht. Die Hauptrechnung verwendet für
Intervallprodukte alle vier Eckprodukte; die Gegenrechnung verwendet
eine getrennt implementierte Fallunterscheidung nach Vorzeichen. Die
Gegenrechnung potenziert einzelne rationale Endpunkte durch binäre
Exponentiation. Beide berücksichtigen die Null bei geraden Potenzen
eines nullhaltigen Intervalls.

Geprüft werden H=F4−F5, T=φ(H), T=Bδ_w+E sowie
E=T|_(w4=w5), einschliesslich der vorgeschriebenen Variablenfreiheit.
Die beiden zusätzlichen symbolischen Tests betreffen ausschliesslich
B=K und B=−K. Die Gegenrechnung bewahrt darüber hinaus einzelne
Koeffizientenidentitäts- und Divisionsbeiträge. Diese zusätzlichen
Diagnosen werden nicht als zwischen beiden Implementierungen identische
Metadaten ausgegeben; verglichen wird der gesamte gemeinsam festgelegte
Familieninhalt mit allen Polynomkoeffizienten.

## Fehlerpfad und Ressourcen

Jede Familie hat einen eigenen 240-Sekunden-Zeitgeber und einen
Monomwächter mit Grenze 200000. Die Zeitmessung beginnt vor der ersten
neuen Polynomkonstruktion der jeweiligen Familie. Alle mutierenden
Polynombeiträge gehen durch den jeweiligen Wächter, auch bei der
Substitution, Quotientenbildung, K-Übernahme und Identitätsrekonstruktion.
Die Grenzen werden nicht als globale Speichergrenze bezeichnet.

Ein Familienfehler wird mit Typ, Meldung und bereits vorhandenen
Teilpolynomen gespeichert; die andere festgelegte Familie bleibt ein
eigener einmaliger Versuch. Dieser Pfad wurde mit vollständig
synthetischen Quellen geprüft: Ein absichtlich falsches N25-Label
erzeugt in beiden Implementierungen einen erhaltenen N25-Fehler,
während N26 anschliessend ausgeführt wird und übereinstimmend besteht.
Die synthetischen Ersatzdaten werden vor dem Funktionsaufruf eingesetzt;
keine Originalquelle wird dabei gelesen oder berechnet.

## Intervallfreigabe und Vollvergleich

Im frühen Lesestand prüfte die Hauptrechnung vor ihrer Intervallphase
nur ihr eigenes symbolisches PASS. Dieser Befund wurde **vor jeder
wissenschaftlichen Ausführung** korrigiert. Beide Programme prüfen
jetzt explizit beide vollständigen Symbol-PASS, leere Fehlerregister,
die beiden Familien, den Planhash, den erfolgreichen vollständigen
Symbolvergleich und seine Erstversiegelungsbindung. Ein bloss
hashgültiges Siegel wird nicht mit einem wissenschaftlichen PASS
gleichgesetzt.

Pro Programm werden genau B und E in genau den 32 festen Fällen
bewertet. Es gibt keine versteckten zusätzlichen H/T/δ_w/K-/C-/Minor-
Bewertungen. Leere Polynome werden mit [0,0] und leerer Termliste
erhalten. Die vollständigen `cases`-Payloads werden exakt verglichen,
einschliesslich aller Potenz-, Produkt-, Term- und Summenintervalle.
Die Integration bindet jeden Potenzschritt nochmals an den originalen
Variablenslot. Sie überprüft die Summenfolge, die ursprünglichen
Zustands- und Boxhashes sowie die geerbte Existenz, M-Regularität,
Uhrgleichheit und den bisherigen offenen Rangstatus.

Der Vergleich dokumentiert die gemeinsamen wissenschaftlichen
Payloads; implementierungsspezifische Monomwächterzählungen oder
zusätzliche Gegenprüfspuren werden getrennt behandelt. Das verhindert
die falsche Behauptung identischer interner Rechenwege.

## Schlussregeln und synthetische Kontrollen

`conclusion` weist Quellen- und Identitätsfehler zuerst zurück.
Die Gleichheits-/Ungleichheitsschlüsse folgen erst danach.
Ein Nullpolynom mit einer anderen gespeicherten Einschliessung als
[0,0] wird abgewiesen. Insbesondere liefert B-Intervall=[0,0]
zusammen mit nullfreiem E immer NOT_CERTIFIED, auch wenn B als
freies Polynom nicht identisch null ist. Nullhaltiges B bei
verschwindendem E bleibt UNDECIDED. Eine nullfreie E-Einschliessung
liefert den Nichtnullschluss ohne Division durch B.

Die mitgelieferten synthetischen arithmetischen Kontrollen und die
synthetischen Schlussregelkontrollen bestehen. Der getrennte
Fehlerfortsetzungstest besteht in beiden Implementierungen. Die
genauen Kontrollzahlen und Codehashes stehen im JSON; sie bezeichnen
keine zusätzlichen wissenschaftlichen Archivfälle.

## Aussagegrenze des Audits

Es wurde keine neue wissenschaftliche Flussdifferenz, Division,
Faktorisierung, Matrixeinschränkung, Rangrechnung oder Originalbox-
Bewertung ausgeführt. Das Urteil bestätigt die geprüften Programme
für die anschliessende gemeinsame Planversiegelung, ohne ein B/E-
Ergebnis vorwegzunehmen. Jede Codeänderung nach diesem Audit benötigt
eine erneute Prüfung ihrer tatsächlichen Bytes vor der Versiegelung.

Die Kontrollen sind interne Software- und Mathematikprüfungen, keine
formale Verifikation oder externe Replikation. Der jetzige Versuch
führt weiterhin keinen neuen C-Ranglauf aus und ändert die
physikalischen Gates nicht.
