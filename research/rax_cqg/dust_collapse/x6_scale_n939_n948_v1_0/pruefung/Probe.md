# N942 · Warum der Dämpfer den Versatz von B nicht beseitigen kann

**Der vorab festgelegte Rücklauf scheitert am Fall 003120210/64.** Auf dieser Bahn bleibt der Relativweg von B während des gesamten Rücklaufs grösser als 3,458764·10⁻⁶. Erlaubt wären am Ende höchstens 3,40925·10⁻⁶. Das Ergebnis gilt für alle vorgesehenen Dämpfungsraten und alle zugelassenen Schaltzeiten. Es betrifft den unveränderten B-Hebel und den festgehaltenen C-seitigen Halter des [Prüfplans](Pruefplan.md).

[Rechnung](probe.py) · [Exakte Brüche](probe.json) · [Ausgangsversuch #697](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1c688b2e7c9945d2aca068b52a35a3c5ea3efc73/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung)

## Die Anfangsdaten können gemeinsam auftreten

Betrachtet wird die freie Bahn mit beiden direkten Verbindungen. In der Matrix 003120210 belegen die Kanten 3, 4 und 5 ab null die Zellen (1,0), (1,1), (1,1) mit einer gemeinsamen Zeile. Das ergibt Profil C1. Die Nummer 64 bezeichnet die Position des Tripels in lexikographischer Ordnung. Die beiden Körper von B starten bei (+ε,−ε) mit Geschwindigkeiten (+η,−η), ε = 10⁻⁶ und η = 10⁻⁵. Die positive Rampe an A hat V = 0,0199. Beide A–B-Kontakte haben den Koeffizienten 0,002. Für die beiden Einschaltungen und entsprechend für die beiden Ausschaltungen werden jeweils gleiche zulässige Folgerdaten und Verzögerungen gewählt. Diese synchronen Kontakte sind im unabhängigen Fehlerkasten enthalten. Alle übrigen Abweichungen vor der Übergabe an B dürfen null sein.

Aus [wiederholung.json](wiederholung.json) werden nur die Präparation und der Zweig des Zeugen übernommen. Die damalige Zusatzdämpfung gehört nicht zur Bahn. Während des synchronen A–B-Kontakts gilt mit der Zeit τ seit dessen Beginn und der Eintrittsgeschwindigkeit u₁ ≥ 0,0198

    u₂(τ) = 2η + (u₁ − 2η)(1 − exp(−2·0,002 τ/m))/2 ≥ 2η.

Daher ist q₂(T) ≥ 2ε + 2η·0,0098000194 = 2,196000388·10⁻⁶. Die beiden alten Rechnungen begrenzen die freie Geschwindigkeit U von B durch L = 0,009889999 und V₊ = 0,010110001. Bis zum ersten elastischen Kontakt vergehen mindestens 0,0001324657. Somit gilt

    q₂(Ein) ≥ 2,196000388·10⁻⁶ + L·0,0001324657 = 3,5060860285343·10⁻⁶.

## Kurzer Beweis an einem erlaubten Spezialfall

Seien a = b = 1000, h₀ = 0 und beide C-Körper anfangs in Ruhe und zentriert. Die direkte elastische Kopplung liefert mit ω² = k(a²+b²)/μ während des Pulses

    u₂(τ) = U(1 + cos(ωτ))/2 ≥ 0,
    u₃(τ) = U(1 − cos(ωτ))/2 ≥ 0.

Betrachte I = q₂ − h/a. Im Puls gilt I′ = (b/a)u₃ ≥ 0. Bei geklemmter Feder bis zum Rücklauf ist I′ = u₂ ≥ 0. Im Rücklauf ist I′ = u₂ − h′/a = 0. Da weder q₂ noch h beim Schalten springen, ist I am Ende mindestens q₂(Ein). Mit |h| ≤ 10⁻⁶ müsste dann q₂ ≥ 3,505086·10⁻⁶ sein. Die beiden Endbedingungen sind unvereinbar, unabhängig von der Dauer oder der genauen Lösung der Dämpfungsgleichung.

## Verschärfung mit unabhängigen Fehlern

Wir behalten den beschriebenen A–B-Vorlauf bei. Nun sind alle C-Starts, beide Übersetzungen, Anfangshub, Federkonstante und die zugelassenen Zeitfehler des Abrufs und Rücklaufs erlaubt. Die folgenden Abschätzungen verwenden weder den Kosinuswert beim Ausschalten noch eine Annäherung an die kritische Dämpfung.

Während des direkten Pulses bleiben b u₂ + a u₃ und E = μ(u₂²+u₃²)/2 + k h²/2 erhalten. Das folgt durch Ableiten mit den beiden entgegengesetzt übersetzten Federkräften. Bei geklemmter Feder und freien Paaren bleibt E gleich. Im Rücklauf bleibt u₃ gleich und es gilt E′ = −μγ u₂² ≤ 0. Die Halter verrichten im Stillstand keine Arbeit. Es folgt für die gesamte betrachtete Zeit ab dem Einrücken

    E ≤ μ(V₊² + 4η²)/2 + k_max ε²/2 < 2,562·10⁻¹⁵,
    |u₂|, |u₃| < S = 0,010123,    |h| < 20,54·10⁻⁶.

Für c = u₃(Ein) gilt |c| ≤ 2η. Mit R = 1005/995 begrenzt das erhaltene gewichtete Geschwindigkeitspaar die Rückwärtsbewegung während des Pulses und beim Austritt

    u₃ = c + (b/a)(U − u₂) ≥ −2η − R(S − L),
    u₂(Aus) = U + (a/b)(c − u₃(Aus)) ≥ L − R(S + 2η).

Damit sinkt I im höchstens 4,79950·10⁻⁶ langen Puls um höchstens 1,238·10⁻⁹. Der früheste Austritt liegt bei 0,0099373057 oder später. Der späteste Rücklaufbeginn ist (0,010004 + 2ε)/(1−η) + 5·10⁻⁸. Die freie Phase kann I somit um höchstens 2,444·10⁻⁸ verringern. Aus den exakten, ungerundeten Grenzen und I(Ein) ≥ q₂(Ein) − ε/995 folgt für den Rücklauf

    I ≥ 3,4794075·10⁻⁶,
    q₂ = I + h/a > 3,458764·10⁻⁶ > 3,40925·10⁻⁶.

Selbst bei einem am Ende zulässigen Hub müsste q₂ mindestens 3,478402·10⁻⁶ betragen. In der Kontrolle ohne Rücklauf reicht bereits die grobe Weggrenze S mal Pulsdauer und danach die untere Austrittsgeschwindigkeit bis zur letzten Schiebermarke für q₂ ≥ 3,424546·10⁻⁶. Für C bleibt die freie Lage ab Übergabe durch 3,188954·10⁻⁶ begrenzt. Der Ausschluss beruht allein auf B.

## Umfang der Gegenprüfung

Die unabhängige Rechnung prüft die SHA-256-Werte des festgelegten Plans und von sieben ursprünglichen JSON-Dateien. Aus den vier freien Matrixeinträgen rekonstruiert sie alle 55 Tabellen und 4 620 Tripelpositionen. Nach Ausschluss der dritten Zeile und Spalte bleiben 232 Fälle ohne, 48 mit einem und 16 mit zwei gemeinsamen Elternorten. Der Abgleich beider Nachweiswege umfasst alle 13 320 Eingaben mit Betriebsart und Anschlüssen. Er liefert 2 368 negative, 8 584 neutrale und 2 368 positive Ausgänge. Dies prüft die Zuordnungen und die alten Intervallgrenzen auf Basis der referenzierten Ergebnisse. Die gesamte Vorstufendynamik wird hier nicht neu integriert.

Die Wärmeaufnahme kann die Bewegungsenergie verringern. Die Beziehung zwischen Relativlage und Hub bleibt während des Rücklaufs bestehen, weil der B-Abgriff seinen Hebel behält. Der Ausschluss bezieht sich allein auf diesen Rücklauf. Es handelt sich um eine interne Modellprüfung.
