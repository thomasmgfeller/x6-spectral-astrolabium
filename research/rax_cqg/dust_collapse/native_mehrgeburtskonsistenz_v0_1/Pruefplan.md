# Prüfplan: native Mehrgeburtskonsistenz N23→N25/N26

Stand: 8. Dezember 2026, Europe/Zurich. Quellenstand: veröffentlichter
PR #461, Commit `e02a0df9b43ae70808d640923b0e4f65336d8b6c`.
Der Plan wird lokal gehasht, bevor die neuen Ergebnisregister erzeugt werden.
Er ist keine externe Präregistrierung und kein Blindtest. Die v15-Koeffizienten
waren bereits im veröffentlichten Anschlussvertrag angegeben; die Quellenlektüre
zeigt außerdem v3 als Kandidaten einer gehaltenen alten Uhrreaktion.

## 1. Einzige Hauptfrage

Können die vorhandenen Fortsetzungen N23→N25 und N23→N26 mit strikt positiven
neuen Gewichten und streng ordnungserhaltenden Uhren an eine unveränderte,
auf ihren alten freien Richtungen stationäre N23-Belegung angeschlossen werden,
wenn keine zusätzlichen Quellen, Wechselwirkungen oder Haltekräfte eingeführt
und keine alten freien Variablen nachträglich gehalten werden?

Der Test umfasst die zwei beziehungsweise drei vorhandenen Geburten zusammen.
Es werden keine neue Geometrie, kein neues Kontaktgesetz, keine Parameterfits
und kein zusätzlicher materieller Empfangsort eingeführt. Die vollständige
Differenzwirkung enthält auch sämtliche Beziehungen zwischen neuen Ereignissen.

## 2. Unveränderte Eingaben und Konventionen

- O={0,…,22}, Z25={23,24}, Z26={23,24,25}; die Originalordnungen und
  gespeicherten Koeffizienten stammen aus dem unveränderten Stationaritätssnapshot.
- Tupel c_(y,x) haben die Reihenfolge (Vergangenheit,Zukunft), während B_xy
  die Matrixzeile Zukunft und Matrixspalte Vergangenheit bezeichnet.
- c(n)=(1,−9,16,−8) für n=0,1,2,3; sonst null. Das offene Intervall enthält
  alle Ereignisse einschließlich solcher mit Nullgewicht.
- B_xx=−a, B_xy=a c_(y,x), a>0. Die Wirkung ist der vorhandene deklarierte
  finite 4D-BD-Staubkandidat, keine neue universelle CST-Dynamik.
- S_C(T,w)=−(1/2)Σ_x w_x[1+Γ_x(T)] mit
  Γ_x=[B(T²)_x−2T_x(BT)_x+T_x²(B1)_x]/2.
- Die ungeänderte alternative Darstellung lautet
  S_C=−(1/2)Σ_x w_x−(a/4)Σ_(y≺x) w_x c_(y,x)(T_x−T_y)².

Alte freie Uhrorte sind {4,5,6,11,12,13,14,15,16,17,18,19,20,21,22};
alte freie Gewichtsorte sind {4,5,6,11,12,13,14,16,18,19,21}.
Gehaltene alte Uhrorte sind {0,1,2,3,7,8,9,10}.
Die alten Nullgewichte an {15,17,20,22} besitzen keine freie infinitesimale
Gewichtsvariation in diesem Vertrag; ihre Uhren bleiben dennoch frei.
Neue freie Orte sind in N25 {23}, in N26 {23,24}, jeweils für Uhr und Gewicht.
Der Terminalort 24 beziehungsweise 25 bleibt für beide Variablen gehalten.

## 3. Abgeleitete Prüfforderungen

Nach unabhängiger Bestätigung der Idealeigenschaft von O und unveränderter
alter Intervallkoeffizienten wird ΔS=S_(O∪Z)−S_O vollständig ausgewertet.
Für jeden alten Ort k muss die symbolische Ableitung ergeben:

    ΔE_Tk = (a/2) Σ_(z∈Z,k≺z) w_z c_(k,z)(T_z−T_k),
    ΔE_wk = 0.

Geprüft werden alle 46 alten Uhr- und 46 alten Gewichtsableitungen über beide
Erweiterungen: 30/22 freie Zeilen und 16/24 gehaltene Zeilen. Ambient berechnete
Ableitungen an festen Nullgewichten werden als polynomiale Kontrollidentitäten
bezeichnet, nicht als zugelassene freie Dichtevariation oder physische Randkraft.
Zusätzlich werden alle neuen Uhr-/Gewichtszeilen mit ihren tatsächlichen
Freiheits- und Randmarken erfasst; sie liefern ohne gemeinsame Lösung keinen
Fortsetzungsnachweis.

Die Rohkoordinatenbrücke s=√(2/(19a)), T=s y, wird mit der Kettenregel geprüft:

    S_native(T(y),w)=−S_raw(y,w)/38,
    S_raw=Σ_x w_x[19+Σ_(y≺x)c_(y,x)(y_x−y_y)²],
    ∂_yk ΔS_native = s ∂_Tk ΔS_native
                  = (1/19)Σ_z w_z c_(k,z)(y_z−y_k).

S_raw ist eine ausdrücklich definierte algebraische Normierung. Abweichende
Benennungen eines archivierten Residuals werden nicht ohne Quellenbeleg
gleichgesetzt. Keine endtypabhängige Zeitneukalibrierung wird vorgenommen.

## 4. Drei unabhängige Rechnungswege

1. **Ordnungsprüfung, Standardbibliothek:** Rekonstruktion aller offenen
   Intervallzahlen und sämtlicher Null-/Nichtnullkoeffizienten direkt aus den
   Relationen; Vergleich mit dem Snapshot. Alle alten Lastzeilen, neue-neue
   Terme und Freiheits-/Randmarken werden registriert. Eine vollständige
   Relabeling-Kontrolle transportiert auch O/Z und Nullgewichtsmarken.
2. **Symbolische Variation, SymPy 1.14.0:** Vollständige Wirkungen und
   Differenzwirkung einschließlich Γ-Produktidentität unabhängig aufbauen,
   alle Variablen differenzieren, Rohbrücke prüfen und Vorzeichenzertifikate
   aus positiven Lücken und Gewichten gewinnen. Kein Import des Ordnungsprüfers.
3. **Exakte zentrale Differenzen, Standardbibliothek:** Die volle Γ-Wirkung
   an festgelegten rationalen synthetischen Kontrollfeldern auswerten.
   Für quadratische Uhr- und lineare Gewichtsterme ist die zentrale Differenz
   exakt. Diese Felder sind keine behaupteten stationären Staublösungen.
   Kein Import der beiden anderen Implementierungen. Die Resultate werden
   anschließend im Gesamtprüfer miteinander verknüpft.

Die synthetischen Kontrollfelder werden für drei festgelegte Fälle j=0,1,2
definiert. Eine aus den tatsächlichen Vorgängerzahlen und einem rein zur
Implementierungskontrolle benutzten stabilen Tie-Breaker berechnete natürliche
Nummerierung gibt Rang r_x. Die Uhren sind
T_x=(r_x+1)+(r_x+1)²/[100(j+1)], die Normierungen a=(1,2/5,7/3),
die Gewichte w_x=(x+1)/[100(j+1)], außer an den expliziten alten Nullorten
{15,17,20,22}, wo w_x=0 gilt. Zentrale Schrittweite h=1/1000.
Die Testnummerierung ist kein Modellparameter und ersetzt keine Ordnung.
Physische Aussagen stammen aus symbolischen Vorzeichenidentitäten, nicht aus
diesen drei Punkten. Nullgewichtsableitungen werden nur ambient algebraisch
kontrolliert; alle zulässigen freien Gewichtsrichtungen bleiben im positiven
Bereich der synthetischen Kontrollen.

## 5. Zertifikate, Rand und zulässige Schlüsse

Der bekannte Kandidat v15 wird unabhängig geprüft:
N25 c_(15,23)=−8, c_(15,24)=0;
N26 c_(15,23)=c_(15,24)=−8, c_(15,25)=0.
Nur tatsächlich belegte strikte Relationen dürfen positive Uhrlücken liefern.
Gemischte Koeffizientenzeilen erhalten ohne weiteren Beweis kein festes
Vorzeichen. Es werden weder unabhängige frei wählbare Lücken behauptet noch
Intervallmittelpunkte als exakte N23-Lösungen eingesetzt.

Eine Nullgewichtskontrolle setzt alle neuen Gewichte auf null und prüft das
Verschwinden von ΔS und alten Lasten. Sie behauptet weder eine physisch
präparierte Vakuumgeschichte noch das Verschwinden aller neuen ambienten
Gewichtsableitungen am Nullatom.

Das Wirkungsdifferential Δq=d_OΔS wird von der in der vorhandenen bedingten
Randkonstruktion benutzten Orientierung p=−∂_T S unterschieden. Gehaltene
Uhrenreaktionen sind auszuweisen; sie sind keine zusätzlich freien
Nullgleichungen. Eine ungewählte kompensierende Zusatzwirkung müsste in den
beibehaltenen freien Richtungen d_O S_comp=−d_OΔS erfüllen. Diese Bedingung
bestimmt noch keinen physischen Mechanismus oder eine Randpräparation.

Ein striktes Zertifikat liefert
`EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT`. Es schließt nur diese
vollständig eingefrorene Fortsetzung mit unverändert freien alten Gleichungen
aus. Angepasste vollständige stationäre Fortsetzungen, eine gemeinsame exakte
Lösung ab {v0,…,v3}, andere begründete Randverklebungen oder eine noch nicht
spezifizierte retardierte Anfangswertdynamik werden dadurch nicht ausgeschlossen.
Retardiertheit des Operators allein macht die Wirkungsgradienten nicht
retardiert. Das Ergebnis ist kein Nachweis physischer Akausalität.

Ohne Ausschluss lautet das notwendige Urteil
`NOT_EXCLUDED_BY_OLD_EOM_TEST`; dies wäre noch kein Existenznachweis.
Der Lauf endet nach diesem endlichen Urteil, unabhängiger Gegenprüfung,
vollständigem Bericht und reproduzierbarem Paket. Die vorhandene bedingte
kanonische Apparatur wird erhalten und nicht erneut gerechnet.

## 6. Statusgrenzen

PASS bezeichnet die korrekte Algebra und Reproduktion des ausdrücklich
benannten Vertrags. Physischer Materietransfer, ein physischer Randimpuls,
gemeinsame Anfangspräparation, Arealradius und Massenkalibrierung werden nicht
durch diesen Test hergestellt. P3 bleibt HOLD; acht Pilotradien und 60
Prüfpunkte bleiben NOT_RUN. Kostenpflichtige externe Rechnung und
GitHub-Schreibaktionen gehören nicht zu diesem Wissenschaftslauf.
