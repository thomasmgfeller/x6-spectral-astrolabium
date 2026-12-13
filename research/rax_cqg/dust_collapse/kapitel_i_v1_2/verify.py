"""Verify the Git checkout, then run the unchanged offline verifier in a temporary directory."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import io
import subprocess
import sys
import zipfile

BASE = Path(__file__).resolve().parent
ARCHIVE = 'X6_Kapitel_I_II_Pruefpaket_v1_2.zip'
DIGEST = 'cc654aa08bd21e09cec0c5bb79dfaa63176b5849ac2ee044ce85f192d6eb25af'


def main():
    if not __debug__ or sys.argv[1:]:
        raise SystemExit('python3 -B verify.py')
    for line in (BASE / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        path = BASE / name
        assert BASE in path.resolve().parents and not path.is_symlink()
        assert sha256(path.read_bytes()).hexdigest() == expected, name

    raw = b''.join((BASE / f'{ARCHIVE}.{i:03d}').read_bytes() for i in range(1, 7))
    assert sha256(raw).hexdigest() == DIGEST
    print('OK · Repository und Reproduktionspaket', DIGEST, flush=True)
    with TemporaryDirectory() as tmp, zipfile.ZipFile(io.BytesIO(raw)) as archive:
        package = Path(tmp) / 'X6_Kapitel_I_II_v1_2'
        assert archive.testzip() is None
        for name in archive.namelist():
            relative = Path(name).relative_to(package.name)
            assert package.resolve() in (package / relative).resolve().parents
            if relative.parts[0] == 'Vorarbeiten' or relative.as_posix() in {
                'SHA256SUMS', 'README.md', 'verify.py'
            }:
                continue
            assert (BASE / relative).read_bytes() == archive.read(name), name
        archive.extractall(tmp)
        subprocess.run([sys.executable, '-B', 'verify.py'], cwd=package, check=True)


if __name__ == '__main__':
    main()
