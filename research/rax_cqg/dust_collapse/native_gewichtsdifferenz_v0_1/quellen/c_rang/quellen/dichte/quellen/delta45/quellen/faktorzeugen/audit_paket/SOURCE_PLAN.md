# Quellen- und Eingabenaudit vor dem Faktorversuch

Dieser Audit liest ausschliesslich die bereits veröffentlichte Sechsargument-Studie. Er führt keine Faktorisierung, keine symbolische Rangrechnung, keine neue Zeugen- oder Faktorintervallauswertung, keine Wurzelsuche und keinen wissenschaftlichen Vollreplay aus.

Verbindliche Veröffentlichung ist PR #469, Merge `199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`, Git-Tree `78ba539598cfb00d87c0edd9098c2ce67dc3f4d7`. Der GitHub-Git-Commit wurde am 9. Dezember 2026 unabhängig gelesen. Die lokale Version `4bdd0821c129b2f7c8a0083a821601988d9c040f` hat denselben Tree. Alle 252 lokalen Studiendateien werden gegen ihre Git-Blobs sowie ihr versiegeltes SHA-256-Manifest geprüft; Dateien und Änderungszeiten müssen unverändert bleiben.

Der Audit bindet den veröffentlichten Anschlussvertrag, das vollständige Abhängigkeitsregister, das Eingabenregister und die alten expandierten Ergebnisse. Die beiden vollständigen ursprünglichen Termlisten werden kanonisch gehasht (JSON `ensure_ascii=False, sort_keys=True, indent=2`, ein Schlussnewline). Zeilen- und Spaltenfolgen dürfen sich nicht ändern.

Alle 32 Fälle werden in der Vertragsfolge N25, N26; jeweils heavy, light; jeweils m=20,...,27 geprüft. Das vollständige `final_state` wird kompakt kanonisch ohne Schlussnewline gehasht und gegen das Eingabenregister, das ursprüngliche Kovektorenregister, das Antwortregister und das alte Zeugenregister verglichen. Die Zuordnung aller variablen Intervalle, tau/W am letzten Slot, die 18 gehaltenen Intervalle je Fall, die vier Nullgewichte und die archivierte Folge bis zur letzten Zustandsbox werden vollständig geprüft. Die ursprünglichen Ausgangsboxen bleiben eine Herkunftsreferenz und werden nicht als neue Testeingaben verwendet.

Ergebnisdatei ist ausschliesslich ein Quellen- und Eingabenregister mit Status PASS oder einem Fehler. Es wird kein wissenschaftlicher Erfolg der späteren Faktordarstellung vorweggenommen. Die Auditdateien werden nur unter `factor_audit` geschrieben; alte Studien bleiben unverändert.
