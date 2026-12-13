"""Validierung der Abbildung 1 und der im Text verwendeten Fallzahlen."""
from pathlib import Path
import struct, csv, json
from fractions import Fraction
from xml.etree import ElementTree as ET
d=Path(__file__).resolve().parent
def abbildung():
    svg=(d/"X6_Kausalordnung.svg").read_text(encoding="utf-8")
    root=ET.fromstring(svg)
    assert root.get("viewBox")=="0 0 1120 1584"
    assert root.get("role")=="img"
    assert "Gerichtete Kausalordnung & Trägergewichte w(x)" in ''.join(root.itertext())
    assert 'Modellprüfung' in svg and 'C₊' in svg and 'Zuordnung offen' in svg
    report=(d/"X6_Kapitel_I_Pruefung_v1_1.html").read_text(encoding="utf-8")
    inline=svg.replace('<svg xmlns=', '<svg class="x6sheet" xmlns=').replace(' width="210mm" height="297mm"','')
    assert inline in report
    png=(d/"X6_Kausalordnung.png").read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack(">II",png[16:24])==(2240,3168)
    rows=list(csv.DictReader((d/'Paare_96.csv').read_text().splitlines()))
    h=list(csv.DictReader((d/'Kontrolle_32.csv').read_text().splitlines()))
    result=json.loads((d/'Ergebnis.json').read_text())
    k=sum(int(x['W_i']!=x['W_j']) for x in rows)
    assert len(rows)==96 and k==66 and result['auswertung']['opposite']==k
    assert f'{k} von {len(rows)} Paaren' in svg
    assert all(Fraction(x['gap_w19'])>0 and Fraction(x['gap_w21'])>0 for x in rows)
    assert len(h)==32 and all(x['W_minus']!=x['W_plus'] and x['gleicher_lokaler_Anker']=='1' for x in h)
    print("OK · Abbildung 1, eingebettetes SVG, PNG-Format, 66/96, beide Gewichte und 32 Gegenpaare")
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne Optimierung starten')
    abbildung()
