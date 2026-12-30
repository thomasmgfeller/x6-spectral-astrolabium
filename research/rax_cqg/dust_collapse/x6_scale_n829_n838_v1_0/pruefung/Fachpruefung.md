# N829–N832 · Fachliche Gegenprüfung

## Wo muss eine Reaktion verschwinden?

Der [Prüfplan](Pruefplan.md) lässt zwei Eingänge und eine direkte Verbindung U nach V zu. Sobald beide X unter U liegen, kann keines zusätzlich direkter Elternort von V sein. Liegt nur eines unter U, muss das andere direkt unter V liegen. Damit sind A und die beiden Rollenzuweisungen von B vollständig. Der Einwand aus N823 allein genügt für A nicht. Das angefügte V trägt zur Gleichung des früheren U bei.

Im [Referenzkern von N828](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/kern.py) zählt Order.add die **verschiedenen** Zwischenorte. Bezeichne mit G die Summe der eingehenden Uhrdifferenzen mit den Schichtfaktoren (1, −9, 16, −8), danach null. Die Reaktionen lauten

    R_U = −m_U G_U + m_V (t_V − t_U)
    R_V = −m_V G_V.

Beide m sind positiv, weil m = Lw mit L > 0 und 0 < w < 1. Es sind also G_U > 0 und G_V = 0 notwendig.

## Kontrolle direkt an der Zeitordnung

Setze xᵢ = t_Xᵢ − r, u = t_U − r und z = t_V − r. Bei A gilt 0 < xᵢ < u < z, bei B nur 0 < x₁ < u < z und 0 < x₂ < z, wenn X₁ die erste Rolle spielt. Zwischen U und X₂ wird in B kein Zeitvergleich benötigt.

Ein einfach belegter Zweig unter U liefert −9u − 16(q−ℓ). Dazu tragen ein r, ein q und zwei Orte mit Zeit ℓ bei. Bei doppelter Belegung bleiben 8u − 8(r−q). Im Referenzkern gilt ℓ < q < r. Daher gelten die strikten Schranken

| Fall | Schranke | Konflikt |
|---|---|---|
| A, s = 0 | G_U < −34u − x₁ − x₂ | G_U < 0 |
| A, s = 1 | G_U < −8u − x₁ − x₂ | G_U < 0 |
| B, jedes s | G_U < −17u − x₁ | G_U < 0 |

Bei A mit s = 2 liegen zwischen jedem der beiden r und V die drei Orte X₁, X₂ und U. Beide r tragen je −8z bei. Jeder Kontakt hat U als einzigen Zwischenort. Damit

    G_V = (z−u) − 9(z−x₁) − 9(z−x₂) − 16z
        = −15z − u − 9(z−x₁) − 9(z−x₂) < 0.

Dieser letzte Widerspruch gilt auch bei ungleichen Kontaktzeiten. Die Begründung benutzt weder eine Wahl zwischen Wurzeln noch die Richtung der Zeitverschiebungen relativ zur Ausgangslösung. Auch die nicht ausgewählten Kontakte erzeugen keine fehlenden Beiträge, da sie zu U und V unvergleichbar bleiben.

## Grenzen

Die Widersprüche gelten bereits unter schwächeren Bedingungen als im Prüfplan. Die zusätzlichen Schutz- und Lastbedingungen können die leere Lösungsmenge nur leer lassen. Für diese Schaltungen existiert somit kein zulässiger Betriebspunkt, an dem die maximale Last oder ein lokaler Messwert ausgewiesen werden könnte. Andere Elternfamilien, festgehaltene Empfänger oder Randgewichte werden hier nicht beurteilt. Eine stationäre Rechnung allein entscheidet weder über eine Bewegungsbahn noch über die allgemeine Möglichkeit kausaler Informationsübertragung.
