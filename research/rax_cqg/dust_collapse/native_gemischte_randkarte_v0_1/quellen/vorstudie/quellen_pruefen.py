"""Verify the byte-preserved 136-file source tree and published method contract."""
from __future__ import annotations
import json
from hashlib import sha256
from pathlib import Path
import re
import sys

if not __debug__:
    raise RuntimeError("Active assertions are required.")
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent


def verify():
    source = ROOT / "quellen/vorstudie"
    record = json.loads((ROOT/"Quellen.json").read_text())
    assert record["source_commit"] == "83945d6def56eb76fbf84206d40ecce034017a59"
    assert record["source_file_count"] == 136
    actual = {}
    for p in source.rglob("*"):
        assert not p.is_symlink()
        if p.is_file():
            actual[p.relative_to(source).as_posix()] = sha256(p.read_bytes()).hexdigest()
    assert actual == record["source_sha256"], "Previous study bytes or membership changed"
    entries = {}
    for line in (source/"SHA256SUMS").read_text().splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)",line)
        assert match
        digest, name = match.groups()
        assert name not in entries and not Path(name).is_absolute() and ".." not in Path(name).parts
        entries[name] = digest
    assert entries == {k:v for k,v in actual.items() if k != "SHA256SUMS"}
    assert len(entries) == 135
    assert actual["audit_intervalle/Antwortregister.json"] == "ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8"
    assert actual["Anschlussvertrag.md"] == record["source_contract_sha256"]
    assert (ROOT/"PLAN.sha256").read_text() == sha256((ROOT/"Pruefplan.md").read_bytes()).hexdigest()+"  Pruefplan.md\n"
    return {"execution_status":"PASS", "source_files":136, "source_manifest_entries":135,
            "source_commit":record["source_commit"], "scientific_source_sha256":actual["audit_intervalle/Antwortregister.json"]}


if __name__ == "__main__":
    print(json.dumps(verify(),sort_keys=True))
