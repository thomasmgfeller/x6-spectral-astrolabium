"""Read-only public Zenodo download check for the X6 Poset Benchmark 1.0.

Use --record NUMBER for a specific version or
--wait SECONDS to allow asynchronous ingestion after publishing the release.
"""
import argparse
import datetime
import hashlib
import json
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

TAG = 'x6-poset-benchmark-v1.0'
MANIFEST = 'b4227c20be8234cefc877c176eb7738ae33b7dd69443dedef36246562b58c71f'
BASE = 'https://zenodo.org/api/records'
TITLE = "X6 Poset Benchmark 1.0 — Certified local solutions for N25 and N26"


def read(url):
    request = urllib.request.Request(url, headers={
        'User-Agent': 'X6-research-archive-audit/1.0 (+https://github.com/thomasmgfeller/x6-spectral-astrolabium)'})
    return urllib.request.urlopen(request, timeout=90)


def discover(wait):
    # The previous software DOI is a starting point only. Never accept it
    # without a matching version and a complete comparison of the study files.
    query = urllib.parse.urlencode({'q': '"' + TAG + '"', 'size': 5})
    urls = [BASE + '/25094604/versions/latest', BASE + '?' + query]
    deadline = time.monotonic() + wait
    while True:
        for url in urls:
            try:
                with read(url) as stream:
                    obj = json.load(stream)
                for item in obj.get('hits', {}).get('hits', [obj]):
                    data = item['metadata']
                    if data.get('version') == TAG:
                        return int(item['id'])
            except (OSError, ValueError, KeyError) as exc:
                print('Discovery:', exc, flush=True)
        if time.monotonic() >= deadline:
            raise SystemExit('No matching public version found yet.')
        print('Waiting for the matching release on Zenodo.', flush=True)
        time.sleep(30)


def check_members(archive):
    names = [p.filename for p in archive.infolist() if not p.is_dir()]
    roots = {name.partition('/')[0] for name in names}
    if len(roots) != 1:
        raise ValueError('Expected one top-level source directory')
    root = roots.pop() + '/'
    if len(names) != 35 or any(p.file_size > 1000000 for p in archive.infolist()):
        raise ValueError('Unexpected export size or file count')
    raw = archive.read(root + 'ARCHIVE_SHA256SUMS')
    if hashlib.sha256(raw).hexdigest() != MANIFEST:
        raise ValueError('Manifest differs from the inspected source')
    expected = {'ARCHIVE_SHA256SUMS': MANIFEST}
    for line in raw.decode('ascii').splitlines():
        digest, name = line.split('  ', 1)
        expected[name] = digest
    if len(expected) != 35 or {root + p for p in expected} != set(names):
        raise ValueError('Source file list mismatch')
    for name, digest in expected.items():
        key = root + name
        if names.count(key) != 1 or hashlib.sha256(archive.read(key)).hexdigest() != digest:
            raise ValueError('Missing, ambiguous or altered file: ' + name)
    return expected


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
    print('Metadata:', meta.get('creators'), meta.get('license'), meta.get('access_right'), flush=True)
    size = int(file['size'])
    if not 0 < size < 2 * 1024**2:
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
            expected = check_members(archive)
    result = {
        'doi': doi, 'version': TAG, 'title': meta['title'],
        'record': record, 'archive': file['key'], 'bytes': size,
        'checksum': file['checksum'], 'sha256': sha.hexdigest(),
        'verified_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'verified_files': len(expected), 'manifest_sha256': MANIFEST,
        'benchmark_sha256': expected['X6_Poset_Benchmark_v1_0.zip'],
        'related_identifiers': meta.get('related_identifiers', []),
    }
    print('ZENODO_VERIFIED ' + json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--record', type=int)
    parser.add_argument('--wait', type=int, default=0)
    args = parser.parse_args()
    record = args.record or discover(args.wait)
    for attempt in range(4):
        try:
            verify(record)
            break
        except OSError as exc:
            if attempt == 3 or not args.wait:
                raise
            print('Retrying download after', exc, flush=True)
            time.sleep(20)
