# Statischer Integrationsaudit vor der wissenschaftlichen Ausführung

**PASS für die festgelegten Defaultaufrufe. Keine Blocker im geprüften
Ablauf.** Die neue wissenschaftliche Symbolik und die 64+64 neuen
Polynomintervallbewertungen waren beim Abschluss dieses Audits noch nicht
ausgeführt; ihre Ergebnisdateien existierten nicht.

Dieser Audit liest die Implementierungen, den Prüfplan, den ursprünglichen
Anschlussvertrag, den Theorie-Vorabaudit, die Quellenbelege und die
vorhandenen synthetischen Kontrollnachweise. Python-Dateien wurden als
Syntaxbaum geparst. Der Auditor hat keine wissenschaftliche Funktion
aufgerufen und weder H/A/R konstruiert noch diese Polynome auf Boxen bewertet.

## Ausdrücklich gebundener Aufrufbereich

Die unabhängige Intervallphase verwendet ausschliesslich ihren Defaultpfad
`audit_unabhaengig/Symbolregister.json`. **Ein Aufruf mit
`--symbol-register`-Override ist nicht Bestandteil dieses Audits, des
wissenschaftlichen Erstlaufs oder der Replays.** Das interne Symbol-Gate
ist für den Default vollständig; die allgemein vorhandene alternative
CLI-Option wird hier nicht freigegeben. Diese enge Grenze wurde vor dem
Plansiegel mit dem Hauptagenten festgehalten.

## Geprüfte Implementierung

Die Hauptrechnung setzt genau die expandierte Monomregel des Vertrags um.
Die getrennte Implementierung verwendet monische Langdivision und prüft
sämtliche Identitäten in rationalen Koeffizientenzellen. Beide erhalten
die vollständige lexikographisch geordnete aktive Variablenmenge und
vollständige Exponentenvektoren. Die ursprünglichen G-Zeilen werden nach
Index und Labels ausgewählt; pbar-Koordinaten werden nicht ergänzt.

Die sparse Polynomcontainer werden nach jedem Monombeitrag überprüft.
Das 200000-Monom-Limit und der 240-Sekunden-Alarm gelten je Ordnung.
Ressourcen- und Identitätsfehler erzeugen keinen erfolgreichen
wissenschaftlichen Datensatz. Die Monitorgrenze betrifft explizite
Dictionary-Zustände, nicht einen globalen Speicherpeak.

Die Intervallarithmetik verwendet rationale Endpunkte. Gerade Potenzen
nullhaltiger Intervalle haben Untergrenze null, ungerade Potenzen erhalten
die Ordnung. Nullpolynome erzeugen ausdrücklich `[0,0]`. Jede der 32
unveränderten Archivboxen wird genau in der Folge A, R bearbeitet. Die
beiden Programme speichern alle Monom-, Produkt-, Summen- und Endintervalle.
Eine neue Bewertung von S, H, delta45 oder dem Minor ist nicht vorgesehen.

Der Integrationscode vergleicht die vollständigen sechs Polynome und
später alle Intervallspuren. Die Schlussregeln unterscheiden Nullschluss,
Nichtnullschluss und unentschiedenen Test. Ein stationär verschwindender
fester Minor lässt den Gesamtrang OPEN. Widersprüche zu den übernommenen
Existenznachweisen werden nicht als Rangzertifikat ausgegeben.

## Siegel und Ausführungsbelege

Beide wissenschaftlichen CLI-Einstiege prüfen vor der Rechnung das
Plansiegel; die Intervallphasen prüfen zusätzlich das Symbol-Gate. Die
unabhängige Implementierung enthielt zunächst nur eine Anweisung an den
übergeordneten Runner. Dieser konkrete Befund wurde **vor** dem Plansiegel
und **vor** jeder wissenschaftlichen Rechnung durch eine eigene interne
Siegelprüfung behoben.

Bestehende Erstlaufdateien werden vor der Rechnung zurückgewiesen und
Ergebnisdateien exklusiv neu angelegt. Die Vergleichsphasen erwarten die
jeweiligen getrennten Erstsiegel. Der Prozessbeobachter speichert reale
Start-/Endzeiten, Exitcodes, Timeoutstatus und vollständige Ausgaben mit
Hashes; er leitet einen Laufstatus nicht aus Sollreferenzen ab.

Der Audit kontrolliert die vorhandenen echten Prozessrecords der fünf
synthetischen Hauptkontrollen und sieben Schlussregelkontrollen sowie
Hashbindung und PASS-Status der 14 unabhängigen synthetischen Kontrollgruppen.
Die Kontrollen lesen keine wissenschaftlichen Quellen. Sie ersetzen keine
Reproduktion der eigentlichen Untersuchung.

Das Plansiegel selbst ist erst nach Abschluss dieses Audits zu erzeugen.
Die folgenden Symbol-, Intervall- und Replaysiegel werden an ihren
vorgeschriebenen Stellen beobachtet. Insbesondere müssen das finale
Originalpaket und eine frisch entpackte finale ZIP-Kopie tatsächlich
vollständig und lesend geprüft werden, einschliesslich der unveränderten
Vorstudien. Ein späterer Erfolg wird durch diesen Vorabaudit nicht vorweggenommen.

## Geprüfte Hashwerte

| Datei | SHA-256 |
| --- | --- |
| `Pruefplan.md` | `f0c3ec2182dc54cfbd72bf3c4a879818769ba2274ea32aaf39e51d9fabcb5737` |
| `hauptrechnung.py` | `d247260944542beeeff1da12b5242ba19e0a1e2c343e0464a2014590fca699cd` |
| `audit_unabhaengig/unabhaengig_pruefen.py` | `a454a2609a47e6aaf1018a8c2afe4bf98e4ac445a640a9089c32ad6014c8144c` |
| `audit_unabhaengig/kontrollen.py` | `8d230feee0e3f3cfe73bdd967e547db3e1c3f7fd4ca769cc3b30c05d85bf07a0` |
| `audit_unabhaengig/Kontrollen.json` | `6143acfd75ffe39eed02d6da85489a9a63e109a8a2d14dbc47d12b8f16af9a8d` |
| `audit_unabhaengig/PLAN.md` | `b5be87b7ecaeb0ecac456c012cfd33590e215cfe0dbc784308501bbe182f9933` |
| `integration_pruefen.py` | `d8bf8e284475cd310055b8040347dc6bc0a017a065e71882d758625aaa964870` |
| `lauf_protokoll.py` | `d1a285e13251e69242863c5b1128130933d1e00c2a2991beb820e4bf2fd0f0da` |
| `Laufumgebung.json` | `d7cb23b970032ac8f5de462c84d11bb69d03bc4602136c006e8e707de9858a4d` |
| `audit_theorie/VORAB_AUDIT.md` | `bcb1602ef4de8aeb65f7f871f9a87a0d94b06e8f9b113d2d2ebf4e66e954fe6c` |
| `audit_paket/source_audit.py` | `57c08113134b7572988ce8d0d453c05a66cce08f3edf70b1a63b7de9b65a9683` |
| `audit_paket/QUELLEN_AUDIT.json` | `090d19a34818fe3068c6c8e6a0610b4f0148802614615cf192314838d6ba1234` |

Der vollständige maschinenlesbare Befund steht in `PREEXEC_AUDIT.json`.
Das ist eine interne, getrennte Agentenprüfung und kein externer Review
oder formal assistierter Beweis.

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**
