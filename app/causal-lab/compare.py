#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NS9. Replay a single archived LLM run and score local parsers, degree test and X6."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "comparison.json"
FROZEN = {
    "language.js": "2640cd6d65912815a23a804ecdccf6525000cd08fda8197b6bfe7210e24a57e7",
    "language_cases.json": "52a6c2c244ec1212dde868b4229659f19ed04ff1ccf94696c50d1fc62bca2b9e",
    "llm_predictions.txt": "74ea612fde8702c38ef491c07246b95897df7843be17c0bb016b5201769efabd",
}
BLIND = "2ac0f89e8a5e431b02460416353137b756e3c334f71675b432734673cb7408a5"
DEFINITE = {"pass", "fail"}
LOCAL = """
'use strict';
const lang = require('./language.js');
const model = require('./model.js');
const input = JSON.parse(require('fs').readFileSync(0, 'utf8'));
function degree(state) {
  return [state, state === null ? 'reject' : model.solve(state).status];
}
function parse(text, mode) {
  let state;
  try {
    state = lang.parse(text, mode).state;
  } catch (e) {
    if (!(e instanceof Error) || !e.message.startsWith('Aussage ')) throw e;
    state = null;
  }
  return degree(state);
}
const out = {llm_degree: input.states.map(degree)};
for (const mode of ['rule','hybrid','neural']) {
  out[mode + '_degree'] = input.texts.map(text => parse(text, mode));
}
process.stdout.write(JSON.stringify(out));
"""


def inputs():
    for name, expected in FROZEN.items():
        assert sha256((HERE / name).read_bytes()).hexdigest() == expected, name
    cases = json.loads((HERE / "language_cases.json").read_text(encoding="utf-8"))
    texts = [case["text"] for case in cases]
    assert len(cases) == len(set(texts)) == 200
    numbered = "".join(f"{i} {text}\n" for i, text in enumerate(texts, 1))
    assert sha256(numbered.encode()).hexdigest() == BLIND
    predictions = []
    for index, line in enumerate((HERE / "llm_predictions.txt").read_text().splitlines(), 1):
        number, state, label = line.split()
        assert int(number) == index
        assert label in DEFINITE | {"open", "conflict", "reject"}
        assert (state == "-") == (label == "reject")
        predictions.append([None if state == "-" else state, label])
    assert len(predictions) == len(cases)
    reference = [case["state"] for case in cases]
    for state in reference + [s for s, _ in predictions]:
        assert state is None or re.fullmatch("[01?]{6}", state)
    return texts, reference, predictions


def x6(state, truth):
    if state is None:
        return [None, "reject"]
    signs = {value for tree, value in truth.items()
             if all(a == "?" or a == b for a, b in zip(state, tree, strict=True))}
    label = "conflict" if not signs else "open" if len(signs) > 1 else signs.pop()
    return [state, label]


def score(gold, rows):
    pairs = list(zip(gold, rows, strict=True))
    matched = sum(r == p for r, p in pairs)
    correct = sum(r[1] == p[1] for r, p in pairs)
    counts = Counter(label for _, label in rows)
    return {
        "verdict_correct": correct,
        "full_pair_correct": matched,
        "state_correct_incl_reject": sum(r[0] == p[0] for r, p in pairs),
        "state_exact_non_null": sum(r[0] is not None and r[0] == p[0] for r, p in pairs),
        "state_accepted": len(rows) - counts["reject"],
        "rejected_valid_text": sum(r[0] is not None and p[0] is None for r, p in pairs),
        "accepted_reject_text": sum(r[0] is None and p[0] is not None for r, p in pairs),
        "definite_correct": sum(p[1] in DEFINITE and r[1] == p[1] for r, p in pairs),
        "definite_wrong": sum(p[1] in DEFINITE and r[1] != p[1] for r, p in pairs),
        "abstain_open_or_reject": counts["open"] + counts["reject"],
        "no_load_verdict_incl_conflict": len(rows) - counts["pass"] - counts["fail"],
        "predicted_counts": dict(counts),
    }


def compare():
    texts, states, llm = inputs()
    proposed = [s for s, _ in llm]
    # No reference labels pass to the JavaScript parsers or degree solver.
    local = json.loads(subprocess.check_output(
        ["node", "-e", LOCAL], cwd=HERE,
        input=json.dumps({"texts": texts, "states": proposed}).encode()))
    verifier = runpy.run_path(str(HERE / "verify_model.py"))
    # Full interval calculation once per labelled tree, reused across cases.
    _, truth = verifier["reference"]()
    gold = [x6(s, truth) for s in states]
    runs = {
        "llm": llm,
        "rule_degree": local["rule_degree"],
        "llm_degree": local["llm_degree"],
        "llm_x6": [x6(s, truth) for s in proposed],
        "hybrid_degree": local["hybrid_degree"],
        "neural_degree": local["neural_degree"],
    }
    result = {
        "schema": "x6.ns9.language/1", "n": len(texts),
        "sha256": {**FROZEN, "numbered_text_only": BLIND, "kern.py": verifier["HASH"],
                   "model.js": sha256((HERE / "model.js").read_bytes()).hexdigest()},
        "reference_counts": dict(Counter(label for _, label in gold)),
        "methods": {name: score(gold, rows) for name, rows in runs.items()},
        "paired_differences": {},
        "case_differences": {},
    }
    for a, b in [("llm", "llm_degree"), ("llm_degree", "llm_x6"),
                 ("rule_degree", "hybrid_degree")]:
        result["paired_differences"][a + "__" + b] = [
            i for i, (left, right) in enumerate(zip(runs[a], runs[b], strict=True), 1)
            if left != right]
    for i, expected in enumerate(gold):
        diff = {key: rows[i] for key, rows in runs.items() if rows[i] != expected}
        if diff:
            result["case_differences"][str(i + 1)] = {"expected": expected, **diff}
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required. Run python3 -IBS compare.py")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate comparison.json")
    args = parser.parse_args()
    report = compare()
    payload = (json.dumps(report, sort_keys=True, separators=(",", ":")) + "\n").encode()
    if args.write:
        OUTPUT.write_bytes(payload)
    elif not OUTPUT.is_file() or OUTPUT.read_bytes() != payload:
        raise SystemExit("NS9 mismatch against comparison.json")
    print("Cases", report["n"], report["reference_counts"])
    print("Method: correct verdict / exact non-null state / wrong definitive / open or reject")
    for name, row in report["methods"].items():
        print(name, row["verdict_correct"], row["state_exact_non_null"],
              row["definite_wrong"], row["abstain_open_or_reject"])
    print("WROTE" if args.write else "PASS", OUTPUT.name)
