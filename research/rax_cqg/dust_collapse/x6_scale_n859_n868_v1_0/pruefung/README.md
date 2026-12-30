# X6-SCALE N859–N868 · Offline-Reproduktion

Im entpackten Verzeichnis mit Python ab 3.10 ohne Zusatzpakete oder Netzwerk ausführen

    python3 -IBS verify.py

Die Prüfung verlangt aktivierte Assertions und einen unveränderten Dateibestand. Sie prüft SHA-256 und die Bindung von Plan und Beschluss an die Daten. Danach erzeugt sie die Intervallrechnungen, Masken, Störversuche und Bilanzen erneut und vergleicht die Ergebnisse mit den JSON-Dateien. SHA-256 schützt gegen unbemerkte Abweichungen. Die öffentliche Prüfsumme des ZIP liegt im übergeordneten Studienverzeichnis.

[Plan](Pruefplan.md) · [Algebra](Algebra.md) · [Einschluss](Einschluss.md) · [Gegenrechnung](Kontrolle.md) · [Fachprüfung](Fachpruefung.md) · [Beschluss](N863.md) · [Auslese](Auslese.md) · [Freigabe und Bilanz](Bilanz.md) · [Einzelstatus](Entscheidung.md)

## N868 · Wissenschaftlicher Abschluss

Die 55 Matrizen beschreiben eine feste endliche Familie. Die Prüfung verbindet N840–848 mit der zeitlichen Z-Auslese N849–858. Die 16 stationären Ausfälle sind hier zulässige zeitliche Eingaben. Die Regel in N859 schirmt nur direkte ältere Schichtbeiträge ab. Die Gleichheit bei erzwungenem Z und das Vorzeichen bei freiem Z hängen zusätzlich an gehaltenen U und einer gemeinsamen Referenz.

N866 liefert einen Gegenversuch zum Übergang auf autonome Weitergabe. Die Freigabe ab Start verändert W bei identischem konstantem Z. Bei freiem Z verfehlt der festgelegte Leser am Fensterbeginn die 64 Ja-Fälle. Die Gleichheit von U- und W-Uhr vor Fensterende verletzt zudem die strikte Ordnung. Werte jenseits dieses Kontakts dienen nur dem Widerspruchsbeweis.

Ein Rekursionstest müsste eine zulässige Quelle für den nächsten Abschnitt, kontrollierte Belastung der vorherigen Stufe, Signaltrennung bei wiederholter Kopplung sowie eine interne Zeitreferenz und Rückstellung nachweisen. Ein Skalentest bräuchte eine Familie wachsender Ordnungen mit unveränderter Anschlussregel und kontrollierten Fehler-, Last- und Energiebilanzen. Der einzelne Anbau von vier Orten liefert weder diesen Grenzübergang noch Selbstähnlichkeit. [CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/984bccf4a0d797012e48e79ab456247ff304f860/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) bleibt massgeblich. Die angenommene Hilfsmechanik begründet keine physikalische oder experimentelle Bestätigung.
