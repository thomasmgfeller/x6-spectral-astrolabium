# CST-DUST · Anfangsreaktionen bei gleicher Präparation

**18. Dezember 2026 · N25 und N26 · Autonomie 5, Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/) · [Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/X6_Anfangsreaktionen.html) · [Reproduktionspaket](X6_Anfangsreaktionen_Pruefpaket.zip) · [Mathematischer Nachweis](pruefung/Nachweis.md) · [Prüfsummen](SHA256SUMS)

## Haben beide Ordnungen ein gemeinsames Tripel?

Nein. In der offenen Variante A von [Autonomie 5](../p3_autonomie_ereignis_21_v0_1/Nachweis.md) bleiben Reihe, Index k, Stellwort W, Steifigkeit K und die vier Impulse gleich. Die Menge der zulässigen Tripel (J₀, J₁, J₂) für N25 hat dann keinen gemeinsamen Punkt mit derjenigen für N26. Alle vier Ausgangszeiten und die zulässigen freien Gewichte dürfen sich unterscheiden.

Wenn beide Ordnungen Lösungen besitzen, unterscheidet sich mindestens eine der drei Reaktionen um mehr als **0,00018962**. Die Zahl ist eine garantierte Untergrenze. Ob sie optimal ist, bleibt offen. Für die 76 Tabellenzeilen decken 1’408 geschlossene Intervalle alle reellen W von 0 bis 4096 ab.

| Bereich | Intervalle | Untergrenze für den grössten absoluten Unterschied |
| --- | ---: | ---: |
| H | 1’024 | > 0,00020636 |
| G | 384 | > 0,00018962 |

Im Referenzfall H mit k = 32, W = 2048, K = 2²¹ und p = (0, −10⁻¹⁴, +10⁻¹⁴, 0) existieren zwei lokal zertifizierte Lösungen mit verschiedenen Tripeln. Deren grösster Unterschied beträgt 0,01772124. Der allgemeine Nachweis verwendet separate rationale Ungleichungen und benötigt für die Trennung keines der beiden Beispiele.

Damit ist die Schnittfrage aus dem [Gutachten zur Uhr bei 21](../p3_uhr_21_gutachten_v0_1/README.md) für diese Modellklasse beantwortet. Eine eindeutige Regel für das gemeinsame Anfangstripel kann höchstens eine Fortsetzung zulassen. Der Befund liefert keine physikalische Auswahlregel und belegt keine Rückwirkung aus der Zukunft. **P3 bleibt auf HOLD.**

## Offline nachrechnen

Nach dem Entpacken im Ordner X6_Anfangsreaktionen oder im Verzeichnis [pruefung](pruefung/) mit Python ab 3.10 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüflauf rekonstruiert die Zeitintervalle, verifiziert die Multiplikatoren, prüft die beiden Referenzlösungen und vergleicht die neu berechneten Tabellen byteweise. Ein zweites Programm kontrolliert die linearen Ungleichungen mit ganzen Zahlen auf denselben Zeitintervallen. Die [Anleitung](pruefung/README.md) beschreibt die optionalen Prüfungen von Herkunft und Anzeigelogik.

[Intervallgrenzen](pruefung/Grenzen.csv) · [Bilanz](pruefung/Bilanz.json) · [Zertifikate](pruefung/Zertifikate.json) · [Herkunft](pruefung/NOTICE) · [Lizenz](pruefung/LICENSE)

~~~text
60b8a2e077067ba6ad4ae024306b8bf6ef492c0457ce9daea2b0b24e59eda56f  X6_Anfangsreaktionen.html
299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515  X6_Anfangsreaktionen_Pruefpaket.zip
~~~
