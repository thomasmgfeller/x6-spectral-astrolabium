# Auffällige Messreihen beurteilen

Das Modul vergleicht eine einzelne, gleichmässig abgetastete Messreihe mit ihrem Anfang. Ein lauter Alarm kennzeichnet einen extremen Einzelwert. Ein leiser Alarm kennzeichnet eine Verschiebung des mittleren Pegels oder eine Änderung der Streuung in einem Zeitfenster. Beide Richtungen zählen. Die Bezeichnungen beziehen sich auf die Streuung der Referenz. Es gibt keine physikalische Schallpegelmessung.

**Grenze für den Einsatz.** Der Versuch mit korreliertem Rauschen in der getrennten Gegenprüfung erzeugte zahlreiche Fehlalarme. Bei zeitlicher Abhängigkeit, Trends, periodischen Signalen oder wechselnden Betriebszuständen ist vor einer Interpretation eine eigene Validierung erforderlich. Das Modul dient zur Sichtung. Ein Alarm liefert weder eine Ursache noch eine Betriebsfreigabe. Ein ausbleibender Alarm schliesst eine Änderung nicht aus.

## Daten vorbereiten

1. Einen ungestörten, repräsentativen Anfangsabschnitt vor der Untersuchung festlegen. Die ersten 128 Werte sind die Voreinstellung. Ein Störfall in der Referenz kann spätere Alarme verdecken oder vortäuschen.
2. Einen Kanal in einheitlichen Einheiten verwenden. Zeitabstände und Ausfälle vor dem Einlesen prüfen. Lücken weder still entfernen noch mit Nullen füllen. Die Funktion kennt ausschliesslich die Reihenfolge der Werte.
3. Auffällige Stellen mit Rohdaten und einem unabhängigen Messkanal vergleichen. Eine reproduzierbare Änderung des Pegels kann auch aus einer veränderten Auswertung entstehen.
4. Vor einem Feldeinsatz die Häufigkeit falscher Alarme auf ungestörten Reihen gleicher Dauer und Abtastrate erheben. Für bekannte Störungen die Trefferquote, das Vorzeichen und die Verzögerung bis zur ersten passenden Meldung ausweisen. Dabei die Einheiten, Seriendauer, Anzahl der Versuche und Prüffenster festhalten.

## Reproduzierbarer Versuch

Im Ordner dieser Datei genügt Node.js ohne Zusatzpakete. Im Browser wird dieselbe Funktion über `window.X6Signal` aufgerufen.

```js
const { detect } = require('./signal.js');
const reference = Array.from({length: 128}, (_, i) => i % 2 ? 1 : -1);
const sample = reference.map(x => x + 0.8);
sample[12] = -2000;
console.log(detect(reference.concat(sample)).events);
```

Ein negativer Impuls liegt am Index 140. Trotz dieser Spitze meldet der zweite Prüfweg auch eine positive Pegelverschiebung. Der Wechsel zwischen −1 und +1 ist ein künstlicher Funktionstest. Die Leistungsbewertung benötigt gesonderte Daten.

## Schnittstelle und Zeitbezug

`X6Signal.detect(values, baseline = 128)` akzeptiert ein Array oder ein numerisches Typed Array mit höchstens 1 000 000 endlichen Zahlen. Die erste Zahl hat den Index 0. Die Referenzlänge muss ganzzahlig sein, mindestens 32 betragen und einen weiteren Prüfwert übrig lassen. Eine unbrauchbare Referenz, insbesondere eine Medianabweichung von null, löst einen Fehler aus. Die Prüfung der Eingabe gilt für die ganze Datei.

Die Rückgabe enthält `version`, `baseline`, `center`, `scale`, `quietReady` und `events`. Vor 24 Prüfwerten ist nur die Impulsprüfung möglich. Dann ist `quietReady` falsch. Jedes längere Fenster wird erst ab seiner vollen Länge ausgewertet.

| Feld je Ereignis | Bedeutung |
|---|---|
| type, kind | loud / impulse, quiet / level oder quiet / spread |
| direction | +1 für einen positiven Impuls, höheren Pegel oder grössere Streuung, −1 für die Gegenrichtung |
| start, end | Erster und letzter Alarmindex einschliesslich beider Grenzen. Der tatsächliche Störungsbeginn kann früher liegen. |
| firstWindow | Fensterlänge beim ersten Alarm, für Impulse 1 |
| peak, score, window | Index des höchsten Betrags der Prüfgrösse, dieser Betrag und die zugehörige Fensterlänge |
| hits | Zahl der gemeldeten Abtastpunkte ohne überbrückte Pausen |

Ein Alarm verwendet nur die Referenz und die bis dahin verfügbaren Werte. Die Ereignisübersicht darf sich beim Anhängen weiterer Daten verlängern und ein späteres Maximum zeigen. Der erste Alarm wird dabei nicht rückdatiert. Das ist eine zeitliche Eigenschaft des Verfahrens und kein Nachweis kausaler Zusammenhänge zwischen Messgrössen.

## Festgelegtes Verfahren 1.0.0

Seien B die Referenzlänge und m der Referenzmedian. Die Skala ist a = 1,4826 · Median(|x − m|) der Referenz. Für jeden Wert werden z = (x − m) / a und y = min(3, max(−3, z)) gebildet. Mittelwert und Stichprobenstandardabweichung der beschnittenen Werte y heissen in der Referenz μ₀ und s₀, im nachlaufenden Fenster der Länge w entsprechend μ und s.

| Prüfung | Vorzeichenbehaftete Prüfgrösse | Alarm ab Betrag |
|---|---|---:|
| Impuls | z | 6 |
| Pegel | (μ − μ₀) / (max(0,75, s₀) · √(1/w + 1/B)) | 3,8 |
| Streuung | ln(max(0,01, s/s₀)) · √(2 / (1/(w−1) + 1/(B−1))) | 4,4 |

Die Impulsprüfung verwendet den unbeschnittenen Wert. Das Begrenzen für die beiden Fensterprüfungen vermindert den Einfluss einzelner grosser Ausschläge. Die Fenster mit 24, 64, 128 und 256 Messwerten enden jeweils am aktuellen Abtastpunkt und enthalten ausschliesslich Werte nach der Referenz. Für Pegel und Streuung gewinnt jeweils der grösste Betrag, bei Gleichstand das kürzere Fenster. Meldungen gleicher Art und Richtung werden bei Impulsen ohne Lücke, sonst über höchstens acht ausgelassene Punkte verbunden. Ein Gegensignal derselben Art beginnt ein neues Ereignis. Verschiedene Arten können sich überlagern.

Die Schwellen sind technische Festlegungen. Die Prüfgrössen sind keine Wahrscheinlichkeiten. Die wiederholte Suche über mehrere Fenster und Zeitpunkte erhöht die Gelegenheit für Fehlalarme. Beschnittene Werte können bei starken Pegelsprüngen zusätzlich einen scheinbaren Rückgang der Streuung bewirken. Die Alarmarten dürfen daher nicht als unabhängige Belege gezählt werden. Sehr kurze schwache Abweichungen und schmalbandige Änderungen bei gleichem Mittel und gleicher Streuung können entgehen.

## Lokale Prüfung

`node test_signal.js` prüft ungültige und kurze Reihen, beide Vorzeichen, Überlagerung, geänderte Einheiten sowie 768 schrittweise verlängerte Datenpräfixe. Die synthetische Gegenprüfung ist von diesen Funktionstests getrennt.
