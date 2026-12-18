# Ereignis 21 · Die scharfe Grenze bei verborgener Stellung

Auf den **1 152 Fällen** der Variante `fest` sind bei fehlerfreier Entscheidung **792 richtige Antworten und 360 Enthaltungen** erreichbar. Eine engere Schranke aus den stationären Gleichungen entscheidet die zwölf bisher zusätzlich offenen Fälle. Sie benötigt weder die wirkliche Stellung an 3 noch die Endverschiebung.

## Modell und zugelassene Information

Grundlage ist [X6 · Retardierte Uhr bei 21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1). Es gelten die dortigen Kopplungen und die **modifizierte** stationäre Aufgabe mit vier gehaltenen Nullzeiten. Die Zeiten sind relativ zu Ereignis 0 mit $t_0=0$ und $t_1=1$. Der Empfänger erhält genau

$$
p=(t_2,\lambda,t_{15},t_{17},t_{20},t_{22},\sigma).
$$

Die vier Zeiten an Nullknoten sind auf $2^{-80}$ kalibriert. Das Bit $\sigma$ legt den Zweig an 21 fest. Die Uhr berechnet daraus $t_{16},t_{19},t_{21}$. Bekannte Konstanten und das Alphabet $A\in\{1152,1920,2176,2944\}$ sind zulässig. Bei identischem Paket muss die Antwort gleich sein. Fallkennung, numerischer Start, Reihenfolge, Feldgewichte, aktuelle Stellung und Endschritt liefern keine weiteren Eingaben.

Setze $x=t_3$, $y=t_2$, $b=t_7$, $\kappa=2^{21}$ und $a=19/6+(A-2048)/\kappa$. Gesucht ist das Urteil

$$
W=1\quad\Longleftrightarrow\quad 17x+15b\le 32t_{21}\le 15x+17b .
$$

Für jede der vier Stellungen prüft der Empfänger das ganze Intervall der beiden Fensterkanten. Er meldet 1, wenn die Uhr sicher innen liegt, 0, wenn sie sicher aussen liegt. Nur bei übereinstimmendem sicherem Urteil für alle vier Stellungen antwortet er verbindlich.

## Warum 360 Enthaltungen unvermeidlich sind

Die sieben Eingabewerte ergeben exakt 96 verschiedene Pakete. Jedes kommt mit vier Stellungen und drei Endschritten vor. Die Urteile folgen aus den Zentren der archivierten Boxen mit Radius $10^{-49}$. Bei beiden Fenstervergleichen liegt der Betrag des Restes in der mit 32 multiplizierten Darstellung über $64\cdot10^{-49}$.

| Nullen je Paket | Einsen je Paket | Zahl der Pakete |
|---:|---:|---:|
| 12 | 0 | 34 |
| 0 | 12 | 32 |
| 3 | 9 | 13 |
| 6 | 6 | 9 |
| 9 | 3 | 8 |

In jeder der 30 gemischten Klassen wäre jede feste Antwort mindestens einmal falsch. Daher sind alle $30\cdot12=360$ Fälle dieser Klassen offen zu lassen. Bei Antwortpflicht beträgt die kleinste Fehlerzahl auf diesem Raster $13\cdot3+9\cdot6+8\cdot3=117$. Bei 84 Enthaltungen lassen sich höchstens sieben Klassen mit je sechs Fehlern auslassen, also 42 Fehler sparen. Die neutrale Ersatzstellung macht 75 Fehler **bei weiteren 84 Enthaltungen**. Das ist kein Widerspruch zur Grenze bei Antwortpflicht.

## Engere obere Schranke für die Zeit an 3

Verwendet werden die Zeitordnung, $0<w_i<1$ ausser an den vier Nullknoten, $w_3=1/8$ sowie $w_7,w_8,w_9,w_{10}<1/250$. Die beiden maximalen Ereignisse haben Zeiten unter 11 und unter 7,1. Für die geprüften Pakete gilt $1{,}999<y<2{,}00001$. Der Prüfer kontrolliert die benötigten Koeffizienten $c_{ij}$ an beiden Ordnungen. Die freien Gewichtszeilen und die benötigten Zeitzeilen lauten

$$
19+\sum_{j\to i} c_{ji}(t_i-t_j)^2=0,
\qquad
\sum_{i\to j}c_{ij}w_j(t_j-t_i)-w_i\sum_{j\to i}c_{ji}(t_i-t_j)=r_i,
$$

mit $r_3=\kappa(x-a)$, $r_7=\kappa(b-7)$ und $r_{11}=0$. Die Pfeile bezeichnen alle wirksamen Kopplungen.

**Ausgangsschranke.** An 7 summieren sich die Beträge je Vorzeichen auf höchstens 76. Daher gilt $|r_7|<76\cdot11/250<4$. An 3 ergibt die Summe der Kopplungsbeträge zunächst $|r_3|<69\cdot11$, also $3<x<4$. Die eingehende Summe mit Gewicht ist $(8x+9-y)/8\in(0,5)$. Die Ziele der ausgehenden Terme liegen vor 7 oder vor dem Endereignis, also weniger als 4,1 Zeiteinheiten nach 3. Die positiven Koeffizienten summieren sich auf 19, die negativen im Betrag auf höchstens 24. Folglich gilt $-104<r_3<78$ und damit $3{,}166<x<3{,}1672$.

**Gewichtszeilen 4, 5, 6 und 11.** Mit $d=x-y$ ergeben die drei gleichen linearen Gleichungen

$$
t_4=t_5=t_6=x+h,\qquad
h=\frac{3+8(x-2)^2-9d^2}{2(16-9y+x)} .
$$

Einsetzen der Endpunkte mit $1{,}16599<d<1{,}1682$ gibt $0{,}67<h<0{,}72$. Für $u=t_{11}-x>h$ gilt

$$
Q(u)=19-8(u+d)^2+16u^2+2(u-h)^2=0 .
$$

Es ist $Q(h)<0$, denn $19-8(d+h)^2+16h^2$ fällt in beiden Variablen für $h<d$ und ist bereits bei $d=1{,}165$, $h=0{,}67$ negativ. Die Ordnung erzwingt somit die grössere Wurzel. Mit den gröberen Grenzen $1{,}165<d<1{,}169$ folgt

$$
F=Q'(u)/2=\sqrt{144d^2+32dh-16h^2-190}\in(4{,}7,5{,}2),
\qquad
u=(8d+2h+F)/10\in(1{,}5,1{,}6).
$$

**Zeitzeilen 11 und 3.** An 11 sind die ausgehenden Koeffizienten zu 7, 8, 12, 14 der Reihe nach $16,-8,1,-9$. Weil $t_{12}<t_7$, folgt nach Weglassen der negativen Terme

$$
w_{11}F\le 16w_7(t_7-t_{11})+w_{12}(t_{12}-t_{11})
< (1+16/250)(7{,}1-3{,}166-1{,}5).
$$

Also ist $w_{11}<0{,}58$. An 3 führen die einzigen positiven Ausgangsterme zu 4, 5, 6 und 11. Daraus folgt

$$
r_3\le 3h+16w_{11}u-(8x+9-y)/8
<3\cdot0{,}72+16\cdot0{,}58\cdot1{,}6-4<14 .
$$

Die bisherige obere Grenze $a+78/\kappa$ lässt sich daher durch **$a+14/\kappa$** ersetzen. Für die zuvor offene reine Klasse `N25_light_24`, Start `zero`, liegt $t_{21}$ selbst bei der höchsten oberen Fensterkante mit $A=2944$ um mehr als $1{,}29898/\kappa$ darüber. Alle zwölf Antworten lauten 0. Die anderen 95 Klassen behalten ihr bisheriges Urteil.

| Regel | Richtig | Offen | Falsch |
|---|---:|---:|---:|
| Bisherige Schranke | 780 | 372 | 0 |
| Engere Schranke | 792 | 360 | 0 |
| Neutralstellung angenommen | 993 | 84 | 75 |

## Reichweite und Nachrechnung

Der Beweis setzt die zertifizierten lokalen Lösungen voraus. Die Kalibrierung und die Wurzelwahl bleiben externe Vorgaben. Aus der Rechnung folgt weder eine globale Eindeutigkeit der stationären Aufgabe noch eine autonome physikalische Erzeugung der Einstellungen. Andere Informationszugänge können die Klassen ändern. Die Schärfe bezieht sich auf die endliche, gleich gezählte Fallmenge.

`pruefen.py` liest nur das über SHA-256 gebundene Originalarchiv. Das Skript prüft die Struktur, berechnet die Uhr unabhängig mit rationalen Schranken und bildet die Urteile vor dem Einlesen der Zielwerte. Danach kontrolliert es die Vorzeichen aus `fest.jsonl` und vergleicht sie mit `Empfang.csv`. Es wiederholt keine Newton- oder Existenzzertifizierung. Aufruf mit Python ab 3.10 und Standardbibliothek im Ordner des Skripts mit dem [Originalarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/X6_Retardierte_Uhr_21_Pruefpaket.zip)

~~~sh
python3 -IBS pruefen.py X6_Retardierte_Uhr_21_Pruefpaket.zip
~~~
