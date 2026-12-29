# SPDX-License-Identifier: Apache-2.0
"""N659–N668. Einmalige Meldung und Grenzen der B-Zähler. Python 3.12."""
from collections import Counter, deque
from itertools import permutations, product
from pathlib import Path
import json


def require(test):
    if not test:
        raise ValueError("N659–668: Gegenprobe fehlgeschlagen")


# Die sechs Einsatzhäufigkeiten stehen in der Reihenfolge ABC links, ABC rechts.
START = (0,) * 6
PAIRS = tuple(a + b for a, b in product("ABC", repeat=2))


def advance(s, pair):
    i, j = "ABC".index(pair[0]), 3 + "ABC".index(pair[1])
    if s[i] != min(s[:3]) or s[j] != min(s[3:]) or max(s[i], s[j]) >= 37:
        return None
    return tuple(n + int(k in (i, j)) for k, n in enumerate(s))


def replay(history):
    s = START
    for pair in history:
        s = advance(s, pair)
        require(s is not None)
    return s


def channel():
    common = ("AA", "BB", "CC", "AA")
    out = []
    for hist in (common, common + ("BB",)):
        s = replay(hist)
        obs = [hist[k] for k in (0, 1, 3)]
        target = advance(s, "BB") is not None
        # Eigener, nur für das Paar vorbereiteter Kanal. Sperre und Abschluss
        # werden vorausgesetzt. Vor dem Abschluss läuft der lokale B-Speicher.
        parity = 0
        for p in hist:
            if p[0] == "B":
                parity ^= 1
        # Genau ein positiv zugestelltes Symbol 0 oder 1, sonst kein Vorschlag.
        def read(symbol):
            return "warten" if symbol is None else ("ja" if symbol else "nein")

        answer = "ja" if target else "nein"
        require(read(parity) == answer and read(None) == "warten")
        require(read(1 - parity) != answer)  # veraltetes Gegensymbol
        out.append(dict(geschichte=hist, sichtbar=obs, zustand=s,
                        symbol=parity, korrekt=answer, vor_Zustellung=read(None),
                        falsche_Altmeldung=read(1 - parity)))
    require(out[0]["sichtbar"] == out[1]["sichtbar"])
    require(out[0]["korrekt"] != out[1]["korrekt"])
    return out


def orders():
    # B und F sind Versand, b und f Empfang. Zuerst B, dann F versandt.
    valid = []
    for order in permutations("BFbf"):
        pos = order.index
        if pos("B") < pos("F") < pos("f") and pos("B") < pos("b"):
            valid.append("".join(order))
    bad = [w for w in valid if w.index("f") < w.index("b")]
    require(len(valid) == 3 and bad == ["BFfb"])
    return dict(alle=valid, fehler=bad, fifo=[w for w in valid if w not in bad])


def ambiguity():
    queue, reached = deque([START]), {START}
    by_B = Counter()
    while queue:
        s = queue.popleft()
        require(sum(s[:3]) == sum(s[3:]) and max(s) - min(s) <= 1)
        by_B[s[1], s[4], advance(s, "BB") is not None] += 1
        for p in PAIRS:
            nxt = advance(s, p)
            if nxt is not None and nxt not in reached:
                reached.add(nxt)
                queue.append(nxt)
    groups = sorted({(i, j) for i, j, _ in by_B})
    rows = [[i, j, by_B[i, j, True], by_B[i, j, False]] for i, j in groups]
    mixed = [row for row in rows if min(row[2:]) > 0]
    require(mixed == [[i, i, 6, 5] for i in range(1, 37)])
    require(len(reached) == 704 and len(groups) == 112)
    require(sum(row[2] for row in rows) == 222)
    require(advance(replay(["BB"]), "BB") is None)
    require(advance(replay(["BB", "AA", "CC"]), "BB") is not None)
    return dict(zustaende=len(reached), sichten=len(groups), mehrdeutig=len(mixed),
                fehler_untergrenze=sum(min(row[2:]) for row in rows),
                spalten=["B_links", "B_rechts", "ja", "nein"], tabelle=rows)


if __name__ == "__main__":
    data = dict(einmal=channel(), ueberholen=orders(), sicht=ambiguity())
    Path("kanal.json").write_text(json.dumps(data, ensure_ascii=False,
                                            sort_keys=True, indent=2) + "\n",
                                  encoding="utf-8")
