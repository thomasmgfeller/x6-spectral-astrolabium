"""Read-only public Zenodo download check for the X6 local clock release.

Run from the tagged checkout. Use --record NUMBER for a specific version or
--wait SECONDS to allow asynchronous ingestion after publishing the release.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

TAG = 'cst-dust-2026-12-11-local-clocks-v0.1'
STUDY = 'research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/'
BASE = 'https://zenodo.org/api/records'
HERE = Path(__file__).resolve().parent
TITLE = "Local Clock Observables and Non-Uniqueness of Stationary Solutions in Finite Causal-Set Dust Models — A Reproducible Study of N25 and N26"


def read(url):
    request = urllib.request.Request(url, headers={
        'User-Agent': 'X6-research-archive-audit/1.0 (+https://github.com/thomasmgfeller/x6-spectral-astrolabium)'})
    return urllib.request.urlopen(request, timeout=90)


def discover(wait):
    # The previous software DOI is a starting point only. Never accept it
    # without a matching version and a complete comparison of the study files.
    query = urllib.parse.urlencode({'q': '"' + TAG + '"', 'size': 5})
    urls = [BASE + '/25061313/versions/latest', BASE + '?' + query]
    deadline = time.monotonic() + wait
    while True:
        for url in urls:
            try:
                with read(url) as stream:
                    obj = json.load(stream)
                for item in obj.get('hits', {}).get('hits', [obj]):
                    data = item['metadata']
                    if data.get('version') == TAG or data.get('title') == TITLE:
                        return int(item['id'])
            except (OSError, ValueError, KeyError) as exc:
                print('Discovery:', exc, flush=True)
        if time.monotonic() >= deadline:
            raise SystemExit('No matching public version found yet.')
        print('Waiting for the matching release on Zenodo.', flush=True)
        time.sleep(30)


def check_members(archive, expected):
    names = [p.filename for p in archive.infolist() if not p.is_dir()]
    roots = {name.partition('/')[0] for name in names}
    if len(roots) != 1:
        raise ValueError('Expected one top-level source directory')
    root = roots.pop() + '/'
    for name, digest in expected.items():
        key = root + name
        if names.count(key) != 1 or hashlib.sha256(archive.read(key)).hexdigest() != digest:
            raise ValueError('Missing, ambiguous or altered file: ' + name)


def verify(record):
    with read(f'{BASE}/{record}') as stream:
        obj = json.load(stream)
    meta = obj['metadata']
    doi = '10.5281/zenodo.' + str(record)
    print('Public record:', obj.get('doi'), meta.get('version'), meta['title'], flush=True)
    if obj.get('doi') != doi or meta.get('title') != TITLE or meta.get('version') != TAG:
        raise ValueError('Unexpected DOI, title or version')
    if len(obj['files']) != 1:
        raise ValueError('Expected one GitHub source archive')
    file = obj['files'][0]
    expected = {}
    for line in (HERE / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ')
        expected[STUDY + name] = digest
    # The deposited citation predates DOI assignment. The copy on main now includes it.
    expected[STUDY + 'CITATION.cff'] = '90d99bda63f14a46e30535b9cb1c018a64bf5dd508c6a72a0a7b234fd0b484b7'
    for name in ['RELEASE_NOTES.md', 'SHA256SUMS']:
        expected[STUDY + name] = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
    expected['.zenodo.json'] = '927b7cdf4152ff49392cc433988cfa3ea7f4e6b09c12f7dc2eb2f85bc64bfb39'
    size = int(file['size'])
    if not 0 < size < 4 * 1024**3:
        raise ValueError('Unexpected archive size')
    url = f"{BASE}/{record}/files/" + urllib.parse.quote(file['key'], safe='') + '/content'
    checksum = hashlib.md5(usedforsecurity=False)
    sha = hashlib.sha256()
    print('Downloading', file['key'], size, 'bytes', flush=True)
    with tempfile.TemporaryFile() as tmp:
        with read(url) as response:
            while block := response.read(1024 * 1024):
                tmp.write(block)
                if tmp.tell() > size:
                    raise ValueError('Oversize response')
                checksum.update(block)
                sha.update(block)
        if tmp.tell() != size or 'md5:' + checksum.hexdigest() != file['checksum']:
            raise ValueError('Size or Zenodo checksum mismatch')
        with zipfile.ZipFile(tmp) as archive:
            check_members(archive, expected)
    result = {
        'doi': doi, 'version': TAG, 'title': meta['title'],
        'record': record, 'archive': file['key'], 'bytes': size,
        'checksum': file['checksum'], 'sha256': sha.hexdigest(),
        'verified_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'member_sha256': expected,
        'related_identifiers': meta.get('related_identifiers', []),
    }
    print('ZENODO_VERIFIED ' + json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--record', type=int)
    parser.add_argument('--wait', type=int, default=0)
    args = parser.parse_args()
    verify(args.record or discover(args.wait))
