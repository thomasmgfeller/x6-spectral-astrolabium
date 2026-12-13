"""Check the published clock downloads without running any code from the archives."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
LOG = "X6_Uhr_21_20261213T164502576770Z.json"
COMMIT = "8359d65707688d0bd35bde93d1655b0a135a198c"


def require(condition, name):
    if not condition:
        raise ValueError(name)


def inventory(data):
    result = {}
    for line in data.decode("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        require(name not in result and not name.startswith("/") and ".." not in name.split("/"), name)
        result[name] = digest
    return result


def check(data, digest, name):
    require(hashlib.sha256(data).hexdigest() == digest, name)


def main():
    downloads = inventory((HERE / "SHA256SUMS").read_bytes())
    archives = ["X6_Uhr_21_" + s + ".zip" for s in ("Drittpruefung", "Referenz", "Colab_Nachweis")]
    singles = [LOG, "X6_Uhr_21_Colab.ipynb", "X6_Uhr_21_Colab_Bericht.html"]
    require(set(downloads) == set(archives + singles), "Downloadliste")
    for name, digest in downloads.items():
        check((HERE / name).read_bytes(), digest, name)
    log = json.loads((HERE / LOG).read_bytes())
    require(log["stand"] == COMMIT and log["status"] == "PASS_VOLL", "Protokoll")
    for name in archives:
        prefix = Path(name).stem + "/"
        with ZipFile(HERE / name) as z:
            files = inventory(z.read(prefix + "SHA256SUMS"))
            expected = {prefix + p for p in files} | {prefix + "SHA256SUMS"}
            require(sorted(z.namelist()) == sorted(expected), name)
            for member, digest in files.items():
                check(z.read(prefix + member), digest, member)
            if name.endswith("_Colab_Nachweis.zip"):
                for item in singles:
                    require(files[item] == downloads[item], item)
                inputs = inventory(z.read(prefix + "Eingaben.sha256"))
                require(len(inputs) == 13 and inputs == log["sha256"], "Eingaben")
                for item, digest in inputs.items():
                    require(Path(item).name == item, item)
                    check((HERE.parent / item).read_bytes(), digest, item)
    print("OK | 6 Downloads, 3 Archivlisten, 13 Originaldateien. Integritätsprüfung ohne Neuberechnung.")


if __name__ == "__main__":
    main()
