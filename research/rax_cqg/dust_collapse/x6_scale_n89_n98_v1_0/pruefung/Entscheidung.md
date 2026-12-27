# N98 · Was lässt sich vorhersagen?

27. Dezember 2026 · X6-SCALE · Interne Untersuchung mit getrennten Gegenrechnungen

**Entscheid.** Keine astronomische Frequenz-, Distanz- oder Beschleunigungsvorhersage aus X freigeben. Selbst bei unveränderter vollständiger Testordnung, derselben Gabeluhr und konstantem Kontaktabstand ändern erlaubte zusätzliche Uhrregeln die Anzeige. Das gilt auch dann, wenn die eigene Uhr die drei Pulse mit exakt gleichem zeitlichem Abstand auslöst. Im Versuch registrieren die beiden Geräte an gleichen Orten ihrer jeweiligen Kette stets dieselbe Zeit. Verglichen werden frühere Sendeintervalle mit späteren Empfangsintervallen. Der Unterschied verschwindet nach dem Anlaufen. Eine Ausbreitungsdynamik oder bleibende Frequenzverschiebung folgt daraus nicht.

## Ausgangslage und Evidenz

[PR 645](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/645), Basis 28f553eccdc8f30f54a402ef339e6c7cf33ef6cf. Die sechs Programme und 24 internen Prüfsummen der [Vorserie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0) wurden unter Python 3.12.16 reproduziert, siehe [Protokoll](Referenzlauf.txt). Neue Rechnungen sind explorativ, teils parallel entwickelt. Die analytischen Argumente werden durch exakte endliche Kontrollen ergänzt. Keine externe Replikation oder Vorregistrierung. Die Programmdateien im Paket sind die vollständigen numerischen Eingaben. Die Zählungen benötigen keine Zufallszahlen.

**Kriterium.** Für eine Identifikation aus gegebenen Eingaben muss eine Messgrösse unter allen in der beanspruchten Klasse zulässigen Vervollständigungen dieser Eingaben gleich bleiben. Ein Gegenpaar widerlegt Eindeutigkeit in der Klasse. Ein physischer Kandidat müsste zusätzlich selbst die Vervollständigung auswählen oder eine robuste Invariante liefern, einschliesslich der Dynamik der Apparate. In N89–98 werden bewusst verschiedene Klassen verglichen. Die Perkolation, das geplante Gabelwachstum, die Stationsordnung und die externen Raumzeiten bilden keine gemeinsame Herleitung.

| Schritt | Prüfentscheid und Reichweite |
|---|---|
| [N89](wachstum/Herleitung.md) | Normierte transitive Perkolation, Pfad- und Umbenennungstest. Mit gleich wahrscheinlichen Stopps 4, 8, 12 und Auswahl reiner Gabeln bleibt das bedingte Mittel unter 1,0016. Die Verteilung mit Mittel zwei wird separat vorgegeben. Eine Herleitung aus der Einzelwirkung fehlt. |
| [N90](kontrolle/Herleitung.md) | Bei offenem Stopp nach einer weiteren Geburt ab (2,3) kann keine vorher fixe Anzeige beide Endlösungen mit Fehler höchstens 0,2155 treffen. Bei festem Viererplan ist der Wert vorausberechenbar. Zusätzliche Ereignisse jenseits der Reichweite schützen ihn bei festen anderen Zeiten. |
| [N91](ablesung/Herleitung.md) | Zähler und zwei gewichtete Anzeigen funktionieren intern unter den angenommenen Feldzeiten. Die Quelle einer physikalischen Eigenzeit bleibt offen. |
| [N92](geometrie/Herleitung.md) | Bei frei kompensierter Streudichte liefern verschiedene Metriken dieselben geordneten Punktmengen. Keine eindeutige Dichte abgeleitet. |
| [N93](quelle/Herleitung.md) | Von der Uhr ausgelöste Pulse bei 0, 2, 4. Bei d = 3 ergeben drei Ableseregeln Frequenzfaktoren 3/2, 1 und 3/4 im frühen Fenster. Später ist der Faktor eins. Ideale Kontakte sind eine Zusatzannahme. Eine physische Lichtdynamik fehlt. |
| [N94](signal/Herleitung.md) | Für den ersten Puls ergeben sich bei Einheitszählung 5/2, 3 oder 7/2 Takte halber Laufzeit je nach Kontaktregel. Ein Abstand in physikalischen Einheiten ist offen. |
| [N95](quelle/Herleitung.md) | Die Schaltung mit einem Bit koppelt die Armzahl an Pulse. Sie lässt den deterministischen Versuch unverändert. Es fehlt ein Nachweis, dass X eine Geometrie verändert. |
| [N96](signal/Herleitung.md) | Gleiche eingehende Schnittlast trotz verschiedener Echos. Reaktionen an gehaltenen Zeiten bleiben offen. [Externe Energiebilanzen](geometrie/Herleitung.md) erfordern eine eigene Druck- und Austauschregel. |
| [N97](geometrie/Herleitung.md) | Statischer, abbremsender und beschleunigter Vergleich mit gleicher Punktmenge. Die beiden expandierenden Referenzen starten gleich. Selbst das Vorzeichen ist ohne weitere Physik offen. |
| N98 | Vergleichskriterium verfehlt. Physische Ausbreitung, dynamische Rückwirkung, astronomische Prognose und Datenfit **NOT_RUN**. Keine Neukalibrierung an bereits verwendeten Daten. Ende der Serie. |

## Trennung vom Staubball

Der [Prüfvertrag CST-DUST-MC-001 v0.1.0](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) mit SHA-256 99893d19f0b8851cdef01456550d1a690f293509fd362fcec9fbf636718f5e34 gilt unverändert für den endlichen Staubball mit Λ = 0. Die offenen externen Lasten und die eingesetzten homogenen Vergleichsräume lösen seine Anforderungen an Materie, Dynamik und Aussenraum nicht. MODEL, CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION bleiben jeweils HOLD. Pilotradien 0/8, P3 0/60 NOT_RUN.

## Quellen zur Einordnung

Die Herleitungen verlinken die jeweils verwendeten Gleichungen und Vorarbeiten. [Rideout und Sorkin](https://arxiv.org/abs/gr-qc/9904062) beschreiben klassisches sequentielles Wachstum. [Perlick](https://arxiv.org/abs/0708.0170) behandelt Radarmessung mit einer Uhr. [Hogg](https://arxiv.org/abs/astro-ph/9905116) erläutert kosmologische Distanzen und Rotverschiebung. [Wands, De-Santiago und Wang](https://arxiv.org/abs/1203.6776) behandeln den Energieaustausch mit einem Vakuumanteil. Keines dieser Referenzmodelle bestimmt die gewählten X6-Geräteregeln.
