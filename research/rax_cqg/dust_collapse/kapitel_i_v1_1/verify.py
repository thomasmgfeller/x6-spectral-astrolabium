"""Start mit python3 -B verify.py, optional --full für archivierte Vorstudien."""
import hashlib
from pathlib import Path
import subprocess
import sys
if not __debug__ or sys.argv[1:] not in ([],['--full'],['--check']):
    raise SystemExit("python3 -B verify.py [--full oder --check]")
d=Path(__file__).resolve().parent
def check():
    for line in (d/'SHA256SUMS').read_text().splitlines():
        h,f=line.split('  ',1)
        assert Path(f).name==f and not (d/f).is_symlink()
        assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h,f
if __name__=='__main__':
    check()
    print("OK · SHA-256 der aufgeführten Dateien",flush=True)
    subprocess.run([sys.executable,'-B',str(d/'verify_map.py')],cwd=d,check=True)
    if '--check' not in sys.argv:
        sys.path.insert(0,str(d))
        import auswertung
        assert Path(auswertung.__file__).resolve().parent==d
        objects=auswertung.auswerten('--full' in sys.argv)
        for f,b in objects.items():
            assert (d/f).read_bytes()==b,f
        print("OK · Gleichheit der Ergebnistabellen und der rationalen Kontrollen",flush=True)
        subprocess.run([sys.executable,'-B',str(d/'querlesen.py')],cwd=d,check=True)
        check()
        print("PASS · Kapitel I · Geltungsbereich gemäss Prüfbericht · P3 HOLD")
