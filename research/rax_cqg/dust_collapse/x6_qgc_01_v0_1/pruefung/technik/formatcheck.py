#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""X6-QGC · Offline-Grenztests. Reine Standardbibliothek, keine Geräte oder Netzwerkaufrufe.
Aufruf: python3 -IBS formatcheck.py [--repo /pfad/zum/x6-spectral-astrolabium]
Die optionale Repositoryprüfung liest nur das bekannte synthetische Beispiel und den Messplan.
Kein .ttbin-Leser, keine Koinzidenzauswertung, keine Abnahme.
"""
import argparse
import csv
from hashlib import sha256
import io
import json
from pathlib import Path
from struct import Struct
from zlib import crc32

# Optikplan_v0_1.pdf S. 6. Das Profil muss ausserhalb des Bytestroms stehen.
TAG = Struct('<QQBBHI')
HEADER = Struct('<8sBBBBIQQQQ')
COUNTS = Struct('<24Q')
CRC = Struct('<I')
FRAME_BYTES = HEADER.size + COUNTS.size + CRC.size
LEGACY = 'OPTIK-CHSH-0.1'
# Demonstrator für die Kanalnummern. Kein bereits eingeführtes X6-Geräteprofil.
Q6 = 'DEMO-6'
CHANNELS = {LEGACY: range(4), Q6: range(6)}
RAW = 'CLICK24-LE'

def check(test, why):
    if not test:
        raise ValueError(why)

def check_tags(data, *, profile, transport):
    """Strenge Testpolitik: lückenlose IDs ab beliebigem Start und schon sortierte ps.
    Die alte Spezifikation fordert monotone IDs. Ein echter Adapter müsste darüber
    hinaus Hardware- und Transportsequenzen prüfen. Bei unbekannten Flags: HOLD.
    """
    check(profile in CHANNELS, 'Profil fehlt oder ist unbekannt')
    check(transport == RAW, 'Explizite Transportangabe fehlt oder passt nicht')
    check(len(data) > 0 and len(data) % TAG.size == 0, 'Länge')
    previous = t_prev = None
    science = transition = 0
    for idx, t, ch, setting, flags, reserved in TAG.iter_unpack(data):
        check(ch in CHANNELS[profile], 'Kanal')
        check(setting in (0, 1, 2, 3, 255), 'Einstellung')
        check(flags == reserved == 0, 'Flags oder Reserve')
        check(previous is None or idx == previous + 1, 'ID-Lücke oder Wiederholung')
        check(t_prev is None or t >= t_prev, 'Zeit fällt')
        previous, t_prev = idx, t
        if setting == 255:
            transition += 1
        else:
            science += 1
    return science, transition

def check_snapshot(data, *, first):
    """Ausschliesslich SGNCv007-Transport, ohne physikalische Zählerbewertung."""
    check(len(data) > 0 and len(data) % FRAME_BYTES == 0, 'Framelänge')
    for n, pos in enumerate(range(0, len(data), FRAME_BYTES)):
        frame = data[pos:pos+FRAME_BYTES]
        magic, version, setting, flags, reserved, cal, start, stop, width, seq = HEADER.unpack_from(frame)
        check((magic, version) == (b'SGNCv007', 7), 'Format')
        check(setting <= 3 and flags == reserved == 0, 'Header')
        check(stop > start and width > 0 and seq == first + n, 'Zeit oder Sequenz')
        check(CRC.unpack_from(frame, 240)[0] == crc32(frame[:240]), 'CRC')
    return len(data) // FRAME_BYTES

def budget(channels, clicks_per_channel, seconds, pause_ms):
    """Dezimale B/s, B gesamt, Ereignisplätze und B für die Pause. Gleichmässiger Zulauf."""
    check(all(type(n) is int and n > 0 for n in (channels, clicks_per_channel, seconds, pause_ms)), 'Einheiten')
    rate = channels * clicks_per_channel
    places = (rate * pause_ms + 999) // 1000
    return rate * TAG.size, rate * TAG.size * seconds, places, places * TAG.size

def reject(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError('Erwartete Zurückweisung blieb aus')

def selftest():
    check((TAG.size, HEADER.size, COUNTS.size, FRAME_BYTES) == (24, 48, 192, 244), 'Formatgrössen')
    idx, ps = 0x0102030405060708, 0x1112131415161718
    data = TAG.pack(idx, ps, 2, 3, 0, 0)
    check(data.hex() == '080706050403020118171615141312110203000000000000', 'Bytefolge')
    check(TAG.unpack(data) == (idx, ps, 2, 3, 0, 0), 'Rücklesen')
    opt = dict(profile=LEGACY, transport=RAW)
    trans = TAG.pack(idx+1, ps, 0, 255, 0, 0)
    check(check_tags(data+trans, **opt) == (1,1), 'Übergänge oder identische Zeiten')
    six = TAG.pack(idx, ps, 5, 3, 0, 0)
    check(check_tags(six, profile=Q6, transport=RAW) == (1,0), 'Sechskanal-Demo')
    for bad in [b'', data[:-1], data+data, six,
                data+TAG.pack(idx+2, ps, 0, 0, 0, 0), data+TAG.pack(idx+1, ps-1, 0, 0, 0, 0),
                TAG.pack(idx, ps, 0, 4, 0, 0), TAG.pack(idx, ps, 0, 3, 1, 0), TAG.pack(idx, ps, 0, 3, 0, 1)]:
        reject(check_tags, bad, **opt)
    reject(check_tags, data, profile=LEGACY, transport='SGNCv007')
    reject(check_tags, data, profile=LEGACY, transport='ttbin')
    reject(check_tags, data, profile='UNKNOWN', transport=RAW)
    reject(check_tags, TAG.pack(idx, ps, 6, 0, 0, 0), profile=Q6, transport=RAW)
    # Auch ganze 6 Frames haben eine durch 24 teilbare Grösse. Länge allein ist kein Format.
    def make(i):
        buf=HEADER.pack(b'SGNCv007',7,0,0,0,17,0,10000,2000,i)+bytes(COUNTS.size)
        return buf+CRC.pack(crc32(buf))
    snapshots=b''.join(make(i) for i in range(6))
    check(len(snapshots) == 61*TAG.size and check_snapshot(snapshots, first=0)==6, 'Formatkollision')
    reject(check_tags, snapshots, **opt)
    reject(check_snapshot, snapshots, first=1)
    reject(check_snapshot, snapshots[:-1]+bytes([snapshots[-1]^1]), first=0)
    reject(check_snapshot, snapshots[:-1], first=0)
    check(budget(4, 100000, 2400, 10)==(9600000,23040000000,4000,96000), 'Vierkanallast')
    check(budget(6, 100000, 2400, 10)==(14400000,34560000000,6000,144000), 'Sechskanallast')
    reject(budget, 4, -1, 2400, 10)
    print('PASS | Bytefolge, ganzzahlige Zeit, Übergang 255, Profilgrenzen, CRC, Sequenzen, Lastrechnung')
    print('PASS | 6 SGNCv007-Frames = 61 Klickgrössen = 1464 Byte. Kein automatisches Umdeuten.')
    print('Annahme | 100000 Klicks/s je Kanal, 2400 s netto, gleichmässige 10-ms-Pause')
    print('Kanäle | Byte/s | Byte netto | Pufferplätze | Puffer in Byte | Faktor zu 1 MBaud 8N1')
    for channels in (2,4,6):
        row=budget(channels,100000,2400,10)
        print(channels,*row,row[0]//100000,sep=' | ')

def repository(path):
    base = path/'experiments'/'photonic-two-qubit'
    plan = base/'optics'/'optikplan-v0.1'
    data = base/'laborbetrieb-v0.1'/'examples'
    fixture = (data/'synthetic_chsh_capture.bin').read_bytes()
    check(fixture == (path/'device/fixtures/synthetic_chsh_capture.bin').read_bytes(), 'Fixture-Abweichung')
    check(check_snapshot(fixture, first=100) == 4, 'Vier Testframes')
    schedule = (plan/'schedule.csv').read_bytes()
    check(schedule == (data/'schedule.csv').read_bytes(), 'Messplan')
    check(sha256(schedule).hexdigest() == '3ceb36b09f84cb82d346a5edf214857601a69402e96be890afa7ca83debccee7', 'Plan-ID')
    rows = list(csv.DictReader(io.StringIO(schedule.decode('utf-8'))))
    check(len(rows)==80 and sum(int(x['duration_s']) for x in rows)==2400,'Laufzeit')
    check(all({r['setting'] for r in rows[k:k+4]}=={'00','01','10','11'} for k in range(0,80,4)), 'Stellungen')
    prot = (plan/'protocol_v0_1.json').read_bytes()
    check(prot == (data/'protocol_v0_1.json').read_bytes(), 'Protokoll')
    p=json.loads(prot)
    check(p['protocol_id']==LEGACY and p['transition_setting_id']==255 and p['coincidence_full_width_ps']==2000,'Planparameter')
    print('PASS | Repository, vier synthetische Frames 100–103 (976 Byte), Plan und Protokoll beider Verzeichnisse identisch')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path)
    args=parser.parse_args()
    selftest()
    if args.repo:
        repository(args.repo)
    print('Nur synthetische Prüfung. Hardware und Transferleistung NOT_RUN.')
