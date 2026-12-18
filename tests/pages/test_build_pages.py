"""Exercise the Pages projection's integrity and deployment boundaries."""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
from html.parser import HTMLParser
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest import mock


sys.dont_write_bytecode = True
REPO_ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "x6_build_pages_under_test", REPO_ROOT / "tools" / "build_pages.py"
)
pages = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pages)
REVISION = "a1" * 20
GITHUB = "https://github.com/thomasmgfeller/x6-spectral-astrolabium"


class Links(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.by_id = {}
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"a", "area"} and "id" in attrs:
            self.by_id[attrs["id"]] = attrs


class BuildPagesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="x6-pages-test-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "repo"
        self.root.mkdir()
        self.output = self.base / "site"
        self.git("init", "-q")

    def git(self, *args):
        return subprocess.check_output(
            ["git", *args], cwd=self.root, stderr=subprocess.STDOUT
        )

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
        return path

    def stage(self):
        self.git("add", "--all")

    def build(self, **kwargs):
        kwargs.setdefault("runtime_files", set())
        kwargs.setdefault("split_downloads", {})
        return pages.build(self.root, self.output, REVISION, **kwargs)

    def test_split_archive_is_verified_before_publication(self):
        name = "packages/study.zip"
        source = f'<a href="{name}">ZIP</a>'
        self.write("index.html", source)
        original = b"PK\x03\x04data\x00\xff"
        digest = hashlib.sha256(original).hexdigest()
        downloads = {name: (2, digest)}
        self.write(name + ".001", original[:4])
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "Missing parts"):
            self.build(split_downloads=downloads)
        self.write(name + ".002", b"wrong")
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "SHA-256 mismatch"):
            self.build(split_downloads=downloads)
        self.assertFalse(self.output.exists())
        self.write(name + ".002", original[4:])
        self.stage()
        before = self.inventory()
        report = self.build(split_downloads=downloads)
        self.assertEqual(self.inventory(), before)
        self.assertEqual((self.output / name).read_bytes(), original)
        self.assertFalse((self.output / (name + ".001")).exists())
        self.assertFalse((self.output / (name + ".002")).exists())
        self.assertEqual((self.output / "index.html").read_text(), source)
        self.assertEqual(report["preexisting_unresolved_navigation_links"], [])
        self.assertEqual(report["content_bytes"], len(source.encode()) + len(original))
        self.assertEqual(report["download_sha256"], {name: digest})

    def inventory(self):
        paths = self.git("ls-files", "-z").decode("utf-8").split("\0")
        return {
            name: hashlib.sha256((self.root / name).read_bytes()).hexdigest()
            for name in paths if name
        }

    def test_rewrites_scientific_navigation_to_commit_and_preserves_all_sources(self):
        report_html = """<!doctype html>
<html><body>
<a id="data" href="../evidence/a%20%26%20%C3%BC.json?raw=1&amp;view=full#section-2">Data</a>
<a id="archive" href="../evidence/reproduction.zip?download=1#package" download>ZIP</a>
<a id="code" href="/x6-spectral-astrolabium/evidence/verify.py#L8">Code</a>
<a id="directory" href="../evidence/source-folder/">Sources</a>
<a id="page" href="../index.html?view=brief#top">Home</a>
<a id="fragment" href="#result">Result</a>
<a id="external" href="https://example.org/paper?q=1&amp;x=2#ref">External</a>
<a id="email" href="mailto:research@example.org">Contact</a>
</body></html>\n"""
        self.write("reports/result.html", report_html)
        self.write("index.html", '<h1 id="top">Research</h1>\n')
        self.write("evidence/a & ü.json", '{"exact": "7/92"}\n')
        self.write("evidence/reproduction.zip", b"PK\x03\x04original-archive\x00\xff")
        self.write("evidence/verify.py", "assert 7 * 92 == 644\n")
        self.write("evidence/source-folder/frozen.txt", "frozen evidence\n")
        self.stage()
        before, index_before = self.inventory(), self.git("ls-files", "--stage", "-z")

        report = self.build()

        self.assertEqual(self.inventory(), before)
        self.assertEqual(self.git("ls-files", "--stage", "-z"), index_before)
        self.assertEqual((self.root / "reports/result.html").read_text(), report_html)
        staged_html = (self.output / "reports/result.html").read_text()
        links = Links(staged_html).by_id
        self.assertEqual(
            links["data"]["href"],
            f"{GITHUB}/blob/{REVISION}/evidence/a%20%26%20%C3%BC.json?raw=1&view=full#section-2",
        )
        self.assertEqual(
            links["archive"]["href"],
            f"{GITHUB}/raw/{REVISION}/evidence/reproduction.zip?download=1#package",
        )
        self.assertIn("download", links["archive"])
        self.assertEqual(links["code"]["href"], f"{GITHUB}/blob/{REVISION}/evidence/verify.py#L8")
        self.assertEqual(
            links["directory"]["href"], f"{GITHUB}/tree/{REVISION}/evidence/source-folder"
        )
        original_links = Links(report_html).by_id
        for key in ("page", "fragment", "external", "email"):
            self.assertEqual(links[key], original_links[key])
        self.assertIn("?raw=1&amp;view=full#section-2", staged_html)
        self.assertFalse((self.output / "evidence").exists())
        self.assertEqual(report["rewritten_navigation_links"], 4)
        self.assertEqual(report["source_commit"], REVISION)
        self.assertFalse(report["source_files_modified"])

    def test_href_text_inside_other_attribute_is_not_rewritten(self):
        source = """<a id="source" title="Example href='unrelated.json'" data-href="unused.json" href="evidence/result.json">Evidence</a>"""
        self.write("index.html", source)
        self.write("evidence/result.json", "{}\n")
        self.stage()
        self.build()

        rendered = (self.output / "index.html").read_text()
        attrs = Links(rendered).by_id["source"]
        self.assertEqual(attrs["title"], "Example href='unrelated.json'")
        self.assertEqual(attrs["data-href"], "unused.json")
        self.assertEqual(attrs["href"], f"{GITHUB}/blob/{REVISION}/evidence/result.json")
        self.assertEqual((self.root / "index.html").read_text(), source)

    def test_resources_runtime_data_and_complete_application_bytes_are_kept(self):
        self.write("index.html", """<link rel="stylesheet" href="styles/main.css">
<script type="module" src="scripts/main.mjs"></script>
<img srcset="media/small.payload 1x, media/large.payload 2x">
<video poster="media/poster.payload"><source src="media/film.payload"></video>
<object data="media/object.payload"></object>
<div style="background-image: url('media/background.payload')"></div>
<script>fetch('data/inline.json'); const dynamicName = 'research/dynamic-' + 17 + '.json';</script>
""")
        payloads = {
            "styles/main.css": b"@font-face {src: url('../fonts/custom.payload?#face')}\n",
            "scripts/main.mjs": b"import './helper.mjs'; fetch(new URL('../data/literal.json?mode=x#v', import.meta.url));\n",
            "scripts/helper.mjs": b"export const answer = 42;\n",
            "data/inline.json": b'{"inline": true}\n',
            "data/literal.json": b'{"literal": 42}\n',
            "fonts/custom.payload": b"font\x00\xff",
            "research/dynamic-17.json": b'{"dynamic": 17}\n',
            "app/lab/arbitrary.fixture": b"complete app tree\x00\xff",
            "assets/other.unfamiliar": b"complete asset tree\n",
        }
        for name in ("small", "large", "poster", "film", "object", "background"):
            payloads[f"media/{name}.payload"] = name.encode() + b"\x00\xff"
        for path, data in payloads.items():
            self.write(path, data)
        self.write("research/unneeded.json", '{"archive": true}\n')
        self.stage()

        self.build(runtime_files={"research/dynamic-17.json"})

        for path, data in payloads.items():
            with self.subTest(path=path):
                self.assertEqual((self.output / path).read_bytes(), data)
        self.assertFalse((self.output / "research/unneeded.json").exists())

    def test_base_url_resolves_resources_and_source_links_without_editing_base(self):
        base_tag = '<base href="https://thomasmgfeller.github.io/x6-spectral-astrolabium/app/">'
        source = base_tag + """
<script src="main.js"></script>
<script>fetch('../data/from-base.json');</script>
<a id="source" href="../evidence/result.json?raw=1#value">Evidence</a>
<a id="app" href="main.html#run">Run</a>
"""
        self.write("historical/standalone.html", source)
        self.write("app/main.js", "window.appReady = true;\n")
        self.write("app/main.html", "<h1>Application</h1>\n")
        self.write("data/from-base.json", '{"available": true}\n')
        self.write("evidence/result.json", '{"frozen": true}\n')
        self.stage()

        self.build()

        rendered = (self.output / "historical/standalone.html").read_text()
        self.assertIn(base_tag, rendered)
        links = Links(rendered).by_id
        self.assertEqual(links["source"]["href"], f"{GITHUB}/blob/{REVISION}/evidence/result.json?raw=1#value")
        self.assertEqual(links["app"]["href"], "main.html#run")
        self.assertEqual((self.output / "data/from-base.json").read_bytes(), b'{"available": true}\n')
        self.assertEqual((self.root / "historical/standalone.html").read_text(), source)

    def test_untracked_files_are_not_published_or_used_as_runtime_dependencies(self):
        self.write("index.html", "<h1>Tracked site</h1>\n")
        self.stage()
        self.write("app/untracked.html", "<h1>Local draft</h1>\n")
        self.write("research/private.json", '{"untracked": true}\n')
        self.build()
        self.assertFalse((self.output / "app/untracked.html").exists())
        self.assertFalse((self.output / "research/private.json").exists())

        with self.assertRaisesRegex(pages.BuildError, "Missing declared runtime"):
            pages.build(self.root, self.base / "another-site", REVISION,
                        runtime_files={"research/private.json"})

    def test_missing_declared_runtime_fails_before_creating_output(self):
        self.write("index.html", "<h1>Site</h1>\n")
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "Missing declared runtime"):
            self.build(runtime_files={"research/missing.csv"})
        self.assertFalse(self.output.exists())

    def test_missing_passive_runtime_resource_fails_before_creating_output(self):
        self.write("index.html", '<iframe src="media/missing.payload"></iframe>\n')
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "Missing runtime resource"):
            self.build()
        self.assertFalse(self.output.exists())

    def test_missing_historical_navigation_is_reported_without_fabricating_url(self):
        source = '<a id="old" href="missing/report.json#result">Historical report</a>\n'
        self.write("index.html", source)
        self.stage()
        report = self.build()
        self.assertEqual((self.output / "index.html").read_text(), source)
        self.assertEqual(report["preexisting_unresolved_navigation_links"], [
            {"source": "index.html", "href": "missing/report.json#result"}
        ])

    def test_output_must_be_new_and_outside_repository(self):
        self.write("index.html", "<h1>Site</h1>\n")
        self.stage()
        existing = self.base / "existing"
        existing.mkdir()
        (existing / "keep.txt").write_text("keep")
        alias = self.base / "repo-alias"
        alias.symlink_to(self.root, target_is_directory=True)
        for output in (self.root, self.root / "new-site", existing, alias / "new-site"):
            with self.subTest(output=output):
                with self.assertRaisesRegex(pages.BuildError, "new directory outside"):
                    pages.build(self.root, output, REVISION, runtime_files=set())
        self.assertFalse((self.root / "new-site").exists())
        self.assertEqual((existing / "keep.txt").read_text(), "keep")

    def test_tracked_symlink_is_rejected(self):
        self.write("index.html", "<h1>Site</h1>\n")
        target = self.base / "outside.txt"
        target.write_text("must not be copied")
        (self.root / "app").mkdir()
        (self.root / "app/link.txt").symlink_to(target)
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "regular tracked files|Symlink"):
            self.build()
        self.assertFalse(self.output.exists())

    def test_existing_dangling_output_symlink_is_not_treated_as_fresh(self):
        self.write("index.html", "<h1>Site</h1>\n")
        self.stage()
        outside_target = self.base / "not-created"
        self.output.symlink_to(outside_target, target_is_directory=True)
        with self.assertRaises(pages.BuildError):
            self.build()
        self.assertTrue(self.output.is_symlink())
        self.assertFalse(outside_target.exists())

    def test_replaced_tracked_parent_directory_symlink_is_rejected(self):
        self.write("index.html", "<h1>Site</h1>\n")
        self.write("app/data.payload", b"original")
        self.stage()
        (self.root / "app/data.payload").unlink()
        (self.root / "app").rmdir()
        outside = self.base / "outside"
        outside.mkdir()
        (outside / "data.payload").write_bytes(b"replacement")
        (self.root / "app").symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(pages.BuildError, "Symlink"):
            self.build()
        self.assertFalse(self.output.exists())

    def test_escaping_passive_url_is_rejected(self):
        self.write("index.html", '<script src="../outside.js"></script>\n')
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "Unsafe local URL"):
            self.build()
        self.assertFalse(self.output.exists())

    def test_only_full_commit_ids_are_accepted(self):
        self.write("index.html", "<h1>Site</h1>\n")
        self.stage()
        for revision in ("main", "a1b2c3d", "../main", "a" * 39):
            with self.subTest(revision=revision):
                with self.assertRaisesRegex(pages.BuildError, "full commit SHA"):
                    pages.build(self.root, self.output, revision, runtime_files=set())
        self.assertFalse(self.output.exists())

    def test_pages_size_thresholds_in_actions(self):
        self.assertEqual(pages.WARNING_BYTES, 700_000_000)
        self.assertEqual(pages.MAX_BYTES, 800_000_000)
        summary = self.base / "summary.md"
        env = {"GITHUB_ACTIONS": "true", "GITHUB_STEP_SUMMARY": str(summary)}
        with mock.patch.dict(os.environ, env):
            for estimate in (406_044_698, 699_999_999, 700_000_000, 700_000_001, 800_000_000):
                with self.subTest(estimate=estimate), redirect_stdout(io.StringIO()) as out:
                    summary.write_text("Previous step\n")
                    pages.check_size(estimate, pages.MAX_BYTES)
                    if estimate < 700_000_000:
                        self.assertEqual(out.getvalue(), "")
                        self.assertEqual(summary.read_text(), "Previous step\n")
                    else:
                        self.assertEqual(out.getvalue().count("::warning "), 1)
                        self.assertTrue(summary.read_text().startswith("Previous step\n"))
                        for text in (out.getvalue(), summary.read_text()):
                            self.assertIn("700 MB warning threshold", text)
                            self.assertIn(f"{estimate:,} bytes", text)
                            self.assertIn(f"{800_000_000 - estimate:,} bytes remain", text)
            with self.assertRaisesRegex(pages.BuildError, "800000001.*800000000"):
                pages.check_size(800_000_001, pages.MAX_BYTES)

    def test_local_warning_uses_final_estimate_and_allows_publication(self):
        self.write("index.html", "Small site")
        self.stage()
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "false"}), \
                mock.patch.object(pages, "WARNING_BYTES", 20_000), \
                redirect_stderr(io.StringIO()) as err:
            report = self.build()
        self.assertLess(report["content_bytes"], report["warning_bytes"])
        self.assertIn(f'WARNING: Estimated Pages archive {report["tar_upper_estimate_bytes"]:,}', err.getvalue())
        self.assertEqual(report["maximum_bytes"], 800_000_000)
        self.assertEqual(json.loads((self.output / "site-build.json").read_bytes()), report)

    def test_byte_gate_accounts_for_archive_overhead_before_writing(self):
        self.write("index.html", "")
        for i in range(20):
            self.write(f"media/icon-{i}.svg", b"")
        self.stage()
        with self.assertRaisesRegex(pages.BuildError, "size gate|byte budget"):
            self.build(max_bytes=4096)
        self.assertFalse(self.output.exists())

    def test_tar_estimate_covers_real_archive_including_large_build_record(self):
        source = "\n".join(
            f'<a href="missing/{i:04d}-{"x" * 90}.json#result">Historical record</a>'
            for i in range(1000)
        )
        self.write("index.html", source)
        self.stage()
        report = self.build()
        record = (self.output / "site-build.json").read_bytes()
        self.assertGreater(len(record), 65_536)
        self.assertEqual(json.loads(record), report)
        archive = io.BytesIO()
        with tarfile.open(fileobj=archive, mode="w", format=tarfile.PAX_FORMAT) as tf:
            tf.add(self.output, arcname=".")
        self.assertLessEqual(len(archive.getvalue()), report["tar_upper_estimate_bytes"])
        self.assertLessEqual(report["tar_upper_estimate_bytes"], report["maximum_bytes"])


if __name__ == "__main__":
    unittest.main()
