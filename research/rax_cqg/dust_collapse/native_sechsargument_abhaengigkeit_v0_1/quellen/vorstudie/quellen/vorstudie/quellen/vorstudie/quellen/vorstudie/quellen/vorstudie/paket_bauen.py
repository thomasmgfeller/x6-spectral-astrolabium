"""Build the complete deterministic offline reduced-gluing study package.

The ZIP timestamp is fixed reproducibility metadata, not a registration time.
Run only after the complete study and Validierung.json have been finalized.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
PREFIX = 'CST_DUST_Reduzierte_Native_Verklebung'
HTML_NAME = PREFIX + '.html'
ZIP_NAME = PREFIX + '_Pruefpaket.zip'
VALIDATION_NAME = PREFIX + '_Validierung.json'
ZIP_TIMESTAMP = (2026, 12, 8, 12, 0, 0)
REGISTER_PATHS = {
    'theory':'audit_theorie/Theorieregister.json',
    'intervals':'audit_intervalle/Intervallregister.json',
    'interval_summary':'audit_intervalle/SUMMARY.json',
    'provenance':'audit_herkunft/Zertifikatsregister.json',
    'boundary_parameters':'audit_herkunft/Randparameterregister.json',
    'provenance_summary':'audit_herkunft/SUMMARY.json',
    'integration':'Integrationsregister.json',
}


def no_symlink_components(path):
    for part in (path, *path.parents):
        if part.is_symlink():
            raise ValueError('Symlink is not allowed: ' + str(part))


def collect(root):
    """Read every regular study file, excluding only manifest and bytecode."""
    snapshot = {}
    def fail(error):
        raise error
    for folder, directories, files in os.walk(root, followlinks=False, onerror=fail):
        base = Path(folder)
        for name in (*directories, *files):
            if (base / name).is_symlink():
                raise ValueError('Symlink is not allowed: ' + str(base / name))
        for name in files:
            path = base / name
            relative = path.relative_to(root)
            if not path.is_file():
                raise ValueError('Non-regular study file: ' + str(path))
            if relative == Path('SHA256SUMS') or '__pycache__' in relative.parts or path.suffix == '.pyc':
                continue
            key = relative.as_posix()
            if any(character in key for character in ('\n', '\r', '\\')):
                raise ValueError('Path cannot be represented portably: ' + repr(key))
            snapshot[key] = path.read_bytes()
    return dict(sorted(snapshot.items()))


def prepare_destination(root, output_dir):
    destination = Path(output_dir).expanduser().absolute() if output_dir is not None else root.parent / 'ausgabe_reduzierte_native_verklebung'
    no_symlink_components(destination)
    destination = destination.resolve()
    if destination == root or root in destination.parents:
        raise ValueError('Output directory must be outside the study directory')
    if destination.exists() and not destination.is_dir():
        raise ValueError('Output path is not a directory: ' + str(destination))
    for name in (ZIP_NAME, HTML_NAME, VALIDATION_NAME):
        target = destination / name
        if target.is_symlink() or (target.exists() and not target.is_file()):
            raise ValueError('Output target must be a regular file or absent: ' + str(target))
    return destination


def check_validation(contents):
    validation = json.loads(contents['Validierung.json'])
    if validation.get('schema_version') != 'native_reduced_gluing_validation_v0_1' or validation.get('execution_status') != 'PASS':
        raise ValueError('A completed reduced-gluing validation is required')
    if validation['P3'] != 'HOLD' or validation['pilot_radii'] != '8 NOT_RUN' or validation['P3_checkpoints'] != '60 NOT_RUN':
        raise ValueError('Research gates differ from the bounded study')
    if validation['pure_BD']['excluded_in_current_old_archive_boxes'] != 32 or validation['archived_pairs']['uniform_reduced_existence'] != 32:
        raise ValueError('Mathematical case scope differs')
    if validation['archived_pairs']['whole_current_old_projection_existence_uniqueness_and_regularity'] != 9 or validation['archived_pairs']['whole_projection_inclusion_not_certified_by_this_enclosure'] != 23:
        raise ValueError('Reduced uniqueness scopes differ')
    if set(validation['audit_register_sha256']) != set(REGISTER_PATHS):
        raise ValueError('Validation register inventory differs')
    for key,path in REGISTER_PATHS.items():
        if sha256(contents[path]).hexdigest() != validation['audit_register_sha256'][key]:
            raise ValueError('Validated register bytes changed: ' + path)
    for path,expected in validation['artifact_sha256'].items():
        if path not in contents or sha256(contents[path]).hexdigest() != expected:
            raise ValueError('Validated artifact bytes changed: ' + path)
    for path,key in [('README.md','report_readme_sha256'),(HTML_NAME,'report_html_sha256'),('Anschlussvertrag.md','next_contract_sha256'),('alles_pruefen.py','runner_sha256'),('Pruefplan.md','plan_sha256')]:
        if sha256(contents[path]).hexdigest() != validation[key]:
            raise ValueError('Core validation binding differs: ' + path)


def build(output_dir=None):
    no_symlink_components(Path(__file__).absolute())
    root = ROOT.resolve(strict=True)
    if not root.is_dir():
        raise ValueError('Study root is not a directory')
    destination = prepare_destination(root, output_dir)
    contents = collect(root)
    required = (HTML_NAME, 'README.md', 'Anschlussvertrag.md', 'Validierung.json',
                'Pruefplan.md', 'PLAN.sha256', 'Laufumgebung.json',
                'alles_pruefen.py', 'paket_bauen.py', 'integration_pruefen.py',
                'Quellen.json', 'audit_herkunft/Quellen.json', 'Bericht_Herkunft.json',
                *REGISTER_PATHS.values())
    for name in required:
        if name not in contents:
            raise FileNotFoundError('Finalize the study before packaging: ' + name + ' is missing')
    contents[HTML_NAME].decode('utf-8')
    check_validation(contents)
    manifest = ''.join(sha256(data).hexdigest() + '  ' + name + '\n'
                       for name,data in contents.items()).encode('utf-8')
    manifest_path = root / 'SHA256SUMS'
    if manifest_path.is_symlink() or (manifest_path.exists() and not manifest_path.is_file()):
        raise ValueError('SHA256SUMS must be a regular file or absent')
    manifest_path.write_bytes(manifest)
    archive_contents = {**contents, 'SHA256SUMS':manifest}
    destination.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix='.cst_reduced_package_', dir=destination) as temporary:
        staging = Path(temporary)
        archive_path = staging / ZIP_NAME
        with ZipFile(archive_path, 'w', compression=ZIP_DEFLATED, compresslevel=9) as archive:
            for name,data in sorted(archive_contents.items()):
                info = ZipInfo(root.name + '/' + name, date_time=ZIP_TIMESTAMP)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                info.compress_type = ZIP_DEFLATED
                archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(archive_path) as archive:
            expected_names = {root.name + '/' + name for name in archive_contents}
            if len(archive.namelist()) != len(expected_names) or set(archive.namelist()) != expected_names:
                raise RuntimeError('ZIP membership differs from the complete study inventory')
            if archive.testzip() is not None:
                raise RuntimeError('ZIP CRC validation failed')
            for name,data in archive_contents.items():
                if archive.read(root.name + '/' + name) != data:
                    raise RuntimeError('ZIP byte comparison failed: ' + name)
        (staging / HTML_NAME).write_bytes(contents[HTML_NAME])
        (staging / VALIDATION_NAME).write_bytes(contents['Validierung.json'])
        if collect(root) != contents or manifest_path.read_bytes() != manifest:
            raise RuntimeError('Study files changed during packaging; finalize them and rebuild')
        receipt = {'status':'PASS', 'files_in_zip':len(archive_contents),
            'manifest_entries':len(contents),
            'zip_timestamp_policy':'Fixed reproducibility metadata; no registration timestamp.',
            'outputs':{}}
        for name in (ZIP_NAME, HTML_NAME, VALIDATION_NAME):
            data = (staging / name).read_bytes()
            receipt['outputs'][name] = {'bytes':len(data), 'sha256':sha256(data).hexdigest()}
        for name in (ZIP_NAME, HTML_NAME, VALIDATION_NAME):
            os.replace(staging / name, destination / name)
    print(json.dumps(receipt, ensure_ascii=False, indent=2))
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', help='Destination outside the study; default: ../ausgabe_reduzierte_native_verklebung')
    args = parser.parse_args()
    build(args.output_dir)
