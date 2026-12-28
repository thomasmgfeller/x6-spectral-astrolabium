# SPDX-License-Identifier: Apache-2.0
"""Local NS11–NS20 browser integration test. Run with python3 test_browser.py.

Requires Node and Python Playwright with Chromium (or CHROMIUM=/path/to/chromium).
Only the local app is served. JSON downloads are replayed in temporary storage.
"""
import json
import os
import random
import re
import subprocess
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import expect, sync_playwright

LAB = Path(__file__).resolve().parent
APP = LAB.parents[1]
SIZES = [(360, 800), (768, 1024), (1200, 900)]


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass

    def do_GET(self):
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
        else:
            super().do_GET()


@contextmanager
def serve():
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(APP))) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/"
        finally:
            server.shutdown()
            thread.join()


def layout(page, state):
    width = page.viewport_size["width"]
    page.evaluate("() => document.fonts.ready")
    actual, required = page.evaluate(
        "() => [innerWidth, Math.max(document.documentElement.scrollWidth, document.body.scrollWidth)]"
    )
    assert required <= actual == width, (state, width, actual, required)


def tab(page, name):
    page.locator(f'nav a[href="#{name}"]').click()
    expect(page.locator("main section:visible")).to_have_count(1)
    expect(page.locator("#" + name)).to_be_visible()


def export(page, button="#save"):
    with page.expect_download() as pending:
        page.locator(button).click()
    downloaded = pending.value
    assert downloaded.suggested_filename.endswith(".json") and not downloaded.failure()
    path = downloaded.path()
    subprocess.run(["node", str(LAB / "replay.js"), str(path)], check=True,
                   stdout=subprocess.DEVNULL)
    report = json.loads(path.read_text(encoding="utf-8"))
    assert report["schema"] == "x6.ns20/1"
    return report


def empty_plan(page):
    tab(page, "plan")
    expect(page.locator("#empty")).to_be_visible()
    expect(page.locator("#active")).to_be_hidden()
    tab(page, "reihe")


def demo_plan(page):
    ui = page.locator
    expect(ui("#source")).to_have_value("mix")
    expect(ui("#baseline")).to_have_value("512")
    expect(ui("#trace")).to_be_visible()
    expect(ui("#events button")).to_have_count(3)
    assert ui("#trace").evaluate(
        "c => c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(x => x !== 0)"
    )
    layout(page, "mixed signal")
    report = export(page)
    assert report["selected"] is None and report["plan"] is None
    assert [(e["kind"], e["direction"], e["start"]) for e in report["analysis"]["events"]] == [
        ("impulse", 1, 640), ("level", 1, 925), ("impulse", -1, 1350)
    ]

    ui("#events button").nth(1).click()
    expect(ui("#active")).to_be_visible()
    expect(ui("#question")).to_contain_text("zweiten Sensors")
    expect(ui("#question button")).to_have_count(3)
    expect(ui("#remaining")).to_have_text(re.compile("^7 von 7 "))
    layout(page, "first comparison")

    def answer(label):
        ui("#question").get_by_role("button", name=label, exact=True).click()

    answer("Nein")
    expect(ui("#question")).to_contain_text("Rohspur")
    expect(ui("#remaining")).to_have_text(re.compile("^4 von 7 "))
    answer("Ja")
    expect(ui("#remaining")).to_have_text(re.compile("^2 von 7 "))
    expect(ui("#reason")).to_contain_text("dasselbe Muster")
    tied = export(page, "#savePlan")
    assert tied["selected"] == 1 and tied["answers"] == {"twin": "0", "raw": "1"}
    assert tied["plan"]["status"] == "tied" and tied["plan"]["candidates"] == ["sensor", "cable"]

    ui("#edit summary").click()
    expect(ui("#answers select")).to_have_count(5)
    expect(ui("#answer-twin")).to_have_value("0")
    ui("#answer-source").select_option("1")
    expect(ui("#reason")).to_contain_text("Keine Modellhypothese passt")
    layout(page, "contradictory answers")
    conflict = export(page, "#savePlan")
    assert conflict["plan"]["status"] == "conflict"
    assert conflict["plan"]["conflict"] == ["twin", "source"]
    ui("#answer-source").select_option("")
    expect(ui("#reason")).to_contain_text("dasselbe Muster")
    ui("#reset").click()
    expect(ui("#remaining")).to_have_text(re.compile("^7 von 7 "))
    answer("Nicht auswertbar")
    expect(ui("#remaining")).to_have_text(re.compile("^7 von 7 "))
    expect(ui("#question")).to_contain_text("Rohspur")
    partial = export(page, "#savePlan")
    assert partial["answers"] == {"twin": "?"} and partial["plan"]["next"] == "raw"
    tab(page, "reihe")
    ui("#events button").first.click()
    expect(ui("#question")).to_contain_text("Impuls")
    expect(ui("#question")).to_contain_text("zweiten Sensors")
    tab(page, "reihe")


def controls(page):
    ui = page.locator
    ui("#source").select_option("null")
    expect(ui("#events button:visible")).to_have_count(0)
    noise = export(page)
    assert noise["analysis"]["ok"] and noise["analysis"]["stopAt"] is None
    assert not noise["analysis"]["events"] and noise["plan"] is None
    empty_plan(page)
    ui("#source").select_option("switch")
    expect(ui("#message")).to_contain_text("639")
    stopped = export(page)
    assert stopped["analysis"]["ok"] and stopped["analysis"]["stopAt"] == 639
    empty_plan(page)
    layout(page, "stopped")
    ui("#source").select_option("periodic")
    expect(ui("#message")).to_contain_text("Abhängigkeit")
    refused = export(page)
    assert not refused["analysis"]["ok"] and refused["analysis"]["reasons"]
    empty_plan(page)
    layout(page, "reference refused")

    # Even an alarm *before* a later stop must not open a plan.
    ui("#source").select_option("own")
    expect(ui("#ownRow")).to_be_visible()
    values = stopped["input"]["text"].splitlines()
    values[540] = "11"
    ui("#text").fill("\n".join(values))
    ui("#run").click()
    early = export(page)
    assert early["analysis"]["events"][0]["start"] == 540
    assert early["analysis"]["stopAt"] == 639
    expect(ui("#events button")).to_have_count(1)
    expect(ui("#events button")).to_be_disabled()
    empty_plan(page)


def imports(page):
    ui = page.locator
    rnd = random.Random(617)
    values = [round(rnd.gauss(0, 1), 5) for _ in range(768)]
    values[614] = 15
    csv = "Zeit,Wert\n" + "".join(f"{i},{x}\n" for i, x in enumerate(values))
    ui("#format").select_option("csv")
    ui("#file").set_input_files({"name": "test.csv", "mimeType": "text/csv", "buffer": csv.encode()})
    expect(ui("#text")).to_have_value(csv)
    expect(ui("#findings")).to_be_hidden()
    ui("#run").click()
    expect(ui("#events button")).to_have_count(1)
    ui("#events button").click()
    expect(ui("#active")).to_be_visible()
    report = export(page, "#savePlan")
    assert report["input"] == {"text": csv, "format": "csv", "baseline": 512}
    assert report["selected"] == 0 and report["analysis"]["events"][0]["start"] == 614
    tab(page, "reihe")
    layout(page, "CSV")
    ui("#text").fill(csv.replace("614,15", "614,NaN"))
    expect(ui("#findings")).to_be_hidden()
    empty_plan(page)
    ui("#run").click()
    expect(ui("#message")).to_contain_text("Zeile 616")
    expect(ui("#findings")).to_be_hidden()
    layout(page, "invalid CSV")
    ui("#text").fill(csv)
    ui("#run").click()
    ui("#events button").click()
    expect(ui("#active")).to_be_visible()
    tab(page, "reihe")
    ui("#file").set_input_files({"name": "new.csv", "mimeType": "text/csv", "buffer": b"0,1\n"})
    expect(ui("#text")).to_have_value("0,1\n")
    expect(ui("#findings")).to_be_hidden()
    empty_plan(page)


def evidence(page):
    ui = page.locator
    tab(page, "archiv")
    records = ui("#spectra .record")
    expect(records).to_have_count(2)
    for i in range(2):
        record = records.nth(i)
        expect(record.locator(".bar")).to_have_count(7)
        record.locator("button").click()
        expect(record).to_contain_text("SHA-256 und alle sieben Maxima bestätigt.")
    if page.viewport_size["width"] == 1200:
        # Whitespace alone keeps all JSON and peaks intact, but must fail SHA-256.
        def change_bytes(route):
            original = route.fetch()
            route.fulfill(response=original, body=original.body() + b" ")

        page.route("**/hanford-data/H1-*.json", change_bytes, times=1)
        records.first.locator("button").click()
        expect(records.first).to_contain_text("Prüfung fehlgeschlagen")
        records.first.locator("button").click()
        expect(records.first).to_contain_text("SHA-256 und alle sieben Maxima bestätigt.")
    ui("#archiv details summary").click()
    expect(ui("#refusals .item")).to_have_count(22)
    layout(page, "archive")
    tab(page, "bilanz")
    for panel, filename in [("scores", "synthetic.json"), ("stress", "stress.json")]:
        expect(ui(f"#{panel} table tbody tr")).to_have_count(11)
        rows = ui(f"#{panel} table tbody tr")
        results = json.loads((LAB / filename).read_text(encoding="utf-8"))
        for index, entry in enumerate(results["results"]):
            counts = entry["candidate"]
            n = counts["eligible"]
            expected = [str(counts[key]) if n else "–" for key in
                        ("nullAny", "pulse", "step", "both", "stopNull")]
            expect(rows.nth(index).locator("td")).to_have_text([f"{n} / 256", *expected])
    layout(page, "benchmark")


def run_size(browser, origin, width, height):
    mobile = width <= 768
    context = browser.new_context(
        viewport={"width": width, "height": height}, locale="de-CH",
        is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1,
        accept_downloads=True, service_workers="block",
    )
    errors = []

    def local_only(route):
        request = route.request
        if request.url.startswith(origin) and request.method == "GET":
            route.continue_()
        else:
            errors.append(f"unexpected request {request.method} {request.url}")
            route.abort()

    context.route("**/*", local_only)
    page = context.new_page()
    page.set_default_timeout(5000)
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("response", lambda r: errors.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    try:
        page.goto(origin + LAB.relative_to(APP).as_posix() + "/index.html")
        demo_plan(page)
        controls(page)
        imports(page)
        evidence(page)
    finally:
        context.close()
        if errors:
            raise AssertionError((width, errors))
    print(f"PASS NS11–NS20 Chromium {width}x{height}")


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    with serve() as origin, TemporaryDirectory() as tmp, sync_playwright() as api:
        browser = api.chromium.launch(executable_path=os.getenv("CHROMIUM"), downloads_path=tmp)
        try:
            for width, height in SIZES:
                run_size(browser, origin, width, height)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
