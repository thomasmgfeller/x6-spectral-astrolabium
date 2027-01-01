# X6-QED · SW131–SW140 · Drei Messwege für ein unabhängiges Veto

1. Januar 2027 · [Studie DE / EN](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw131_sw140_v1_0/index.html#de) · [PDF](X6_QED_SW131_SW140.pdf) · [Offline-Prüfpaket](X6_QED_SW131_SW140_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS) · [Einzelstatus](status.json)

**SW135 STOP für Spannungsfenster V, Ladungsintegration L, Flankenwächter F und die gemeinsame Kontrolle VLF. SW140 HOLD für die experimentelle Vorbereitung.** Die Zusatzmelder am belasteten D-Eingang entdecken den bisherigen 20-ps-Fehler. Ein 0,5 ps langer Gegenpuls zur tatsächlichen P-Anforderung kann jedoch alle drei Melder gleichzeitig passieren. Ein einzelner beliebig gestörter C-Zweig genügt.

## SW140 · Bilanz

Die [Basis #713](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/713) schliesst eine Garantie bei rein nachgelagerter Beobachtung aus. SW125 bleibt PASS für diesen Satz. SW131 öffnet drei neue Messwege vor der Auswahl der Speicherschiene. Die Spannung wird über 8 ps gemittelt und auf ein Fenster geprüft, die Ladung über 32 ps integriert und in Achteln codiert. Ein laufender Übergang kann frühestens nach 2 ps gemeldet werden. Die Messwerte **vor** der Codierung ändern sich. Bei 0,5 ps erreichen sie im betrachteten Beispiel keine neue Ausgabestufe. Die Quittung des tatsächlich geschriebenen Werts ist echt.

In einer vollständigen intakten 5-ns-Kontrolle müssen alle 36 000 IDs nutzbar bleiben. An START 23 speichert die Zelle in einem gestörten Versuch eine Null bei anliegender Eins. An START 26 speichert sie in einem getrennten Versuch eine Eins bei anliegender Null. Der Leser erhält jeweils alle Beobachtungen der Pflichtkontrolle und gibt die Serie frei. Die Statistik bleibt identisch. Verletzt ist die Bitpflicht. Die öffentliche Positiv-, Negativ- und Positivfolge 6901–6903 bleibt auswertbar.

Die [unabhängige Gegenrechnung](SW134_Kritik.md) konstruiert eine ganze Familie zentrierter Gegenpulse mit 0 < w ≤ 1 ps an einem zulässigen Lastpunkt. Sie berücksichtigt die längere analoge Spur und die exakten regulären Ausgangszeiten. Die Zeitabstimmung im gestörten Zweig ist eine Existenzkonstruktion unter dem unveränderten Modell. Ihre technische Einstellbarkeit wurde nicht gemessen. Bei 32 µs Referenzabstand und 6–9 fF zusätzlicher Last verbleiben bedingt 0,05 ps Reserve. Die Lastanforderung für beliebige Folgen ist offen. Der STOP stützt sich auf das konkrete zulässige Paar.

| Schritt | Ergebnis |
|---|---|
| [SW131](Pruefplan.md) | [Prüfplan vor Auswertung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/a5e64e0caab0f716b96bb1f9a1833459a8cfcc2b) |
| [SW132](SW132.md) | 49,95 ps bedingte Hülle, 49,949750 ps Rastermaximum |
| [SW133](SW133.md) | Drei Messwege und gemeinsames Veto simuliert |
| [SW134](SW134.md) | [Nachweise vor Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/d82bd6698b12858fb6b4c3fb16e2b27141f73073), zehn gezielte Vollserienvarianten und unabhängige Gegenprüfung |
| [SW135](SW135.md) | [Vier STOP-Entscheide](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ed9c916404b51162bdffac61e395d6ade0a6afba) |
| SW136 Bauteiltoleranzen und Temperatur | NOT_RUN |
| SW137 Vertiefte Prüfung gemeinsamer Störungen | NOT_RUN |
| SW138 Integration und FPGA-Teilsynthese | NOT_RUN |
| SW139 Neuer synthetischer Blindtest | NOT_RUN |
| SW140 Bilanz | Abgeschlossen, experimentelle Vorbereitung HOLD |

Die Vorprüfungen von Toleranzgrenzen und Ausfällen sowie die Wiederholung öffentlicher Serien ersetzen keinen der vier ausgelassenen Schritte. SW85, SW95, SW105 und SW115 bleiben STOP. Die zugehörigen Folgeprüfungen bleiben NOT_RUN. Keine Hardware-, Photonen-, Labor- oder QKD-Freigabe. Kein allgemeiner Ausschluss anderer Messverfahren.

**Nächste Forschungsfrage.** Gibt es unter den zulässigen Lasten eine garantierte Mindestfläche der analogen Abweichung, die auch beim kürzesten logischen Wechsel die Streuung einer intakten Kontrolle übersteigt? Bei der untersuchten Einpolansteuerung geht die Treiberdauer für w gegen null gegen τ ln 2. Eine positive Fläche allein garantiert jedoch keine Trennung bei Toleranzen, anderen Ansteuerungen, Mehrfachwechseln und Sensorfehlern. Zu prüfen wäre die kleinste tatsächlich zugängliche Abweichung über die gesamte Fehlerklasse, ohne Mindestpulsdauer vorauszusetzen.

## Wiederholung

Im Checkout oder nach Entpacken unter X6_QED_SW131_SW140 in research/x6_qed/sw131_sw140_v1_0 wechseln. Python 3.12.16, Standardbibliothek. Die äussere Liste enthält auch das ZIP, die innere die entpackte Studie.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[verify.py](verify.py) kontrolliert die Studieninhalte, [226 Referenzdateien](reference.json), frühere Entscheide und fünf neu erzeugte JSON-Ausgaben byteweise. [Zeit](zeit132.py), [Gegenrechnung](kritik134.py), [Messwege](melder133.py), [Kontrollen](kontrollen134.py), [Grenzfälle](grenztest134.py), [Vollserien](serien134.py). Nur der Kurzlauf mit `--quick` übernimmt [serien134.json](serien134.json) aus dem Archiv. Allgemeine Beweisschritte sind in den verlinkten Texten nachzuvollziehen.
