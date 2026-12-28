# SPDX-License-Identifier: Apache-2.0
"""Local NS21–NS30 browser integration test. Run with python3 test_browser.py.

Requires Node and Python Playwright with Chromium (or CHROMIUM=/path/to/chromium).
Only the local app is served. JSON downloads are replayed in temporary storage.
"""
import json
import os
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


def download(page, button, extension):
    with page.expect_download() as pending:
        page.locator(button).click()
    received = pending.value
    assert received.suggested_filename.endswith(extension) and not received.failure()
    return received.path()


def export(page, button):
    path = download(page, button, ".json")
    subprocess.run(["node", str(LAB / "report.js"), str(path)], check=True, stdout=subprocess.DEVNULL)
    record = json.loads(path.read_text(encoding="utf-8"))
    assert record["schema"] == "x6.ns30/1" and record["scope"] == "exploratory"
    assert record["input"]["mode"] == ("channels" if button == "#exportMulti" else "trace")
    return record


def canvas(node):
    expect(node).to_be_visible()
    assert node.evaluate(
        "c => c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(x => x !== 0)"
    )


def demo(page):
    ui = page.locator
    expect(ui("#vergleich")).to_be_visible()
    expect(ui("#case")).to_have_value("sensor")
    expect(ui("#dataPanel")).to_be_visible()
    expect(ui("#diagnosis")).to_be_visible()
    expect(ui("#outcome")).to_have_attribute("data-status", "single")
    expect(ui("#evidence .channel")).to_have_count(5)
    canvas(ui("#traces"))
    expect(ui("#before")).to_contain_text(re.compile("sensor", re.I))
    expect(ui("#before")).to_contain_text(re.compile("leitung", re.I))
    expect(ui("#after")).to_contain_text(re.compile("sensor", re.I))
    expect(ui("#after")).not_to_contain_text(re.compile("leitung", re.I))
    layout(page, "independent tap")
    record = export(page, "#exportMulti")
    assert record["comparison"]["before"] == ["sensor", "cable"]
    assert record["comparison"]["candidates"] == ["sensor"]
    ui("#case").select_option("weakTap")
    expect(ui("#outcome")).to_have_attribute("data-status", "counterexample")
    expect(ui("#outcome")).to_contain_text("Fehlzuordnung")
    bad_tap = export(page, "#exportMulti")
    assert bad_tap["counterexample"]["origin"] == "sensor"
    assert bad_tap["comparison"]["candidates"] == ["cable"]
    for case in ["cable", "missing", "source", "local", "converter", "delay", "conflict", "quiet"]:
        ui("#case").select_option(case)
        expect(ui("#outcome")).not_to_be_empty()
        expect(ui("#evidence .channel")).to_have_count(5)
        status = {"quiet": "hold", "missing": "open", "delay": "open", "conflict": "conflict"}.get(case, "single")
        expect(ui("#outcome")).to_have_attribute("data-status", status)
        if case in ("cable", "missing"):
            expect(ui("#after")).to_contain_text(re.compile("leitung", re.I))
        if case == "missing":
            expect(ui("#after")).to_contain_text(re.compile("sensor", re.I))
        layout(page, case)
    ui("#case").select_option("sensor")
    ui("#direction").select_option("-1")
    ui("#kind").select_option("level")
    expected = page.evaluate("X6Channels.demo('sensor','level',-1)")
    csv = download(page, "#csv", ".csv").read_text(encoding="utf-8-sig")
    assert csv.strip() == expected.strip()
    record = export(page, "#exportMulti")
    assert record["input"]["direction"] == -1 and record["input"]["kind"] == "level"
    assert record["comparison"]["candidates"] == ["sensor"]
    layout(page, "negative level")
    return csv


def imports(page, csv):
    ui = page.locator
    ui("#case").select_option("own")
    expect(ui("#import")).to_be_visible()
    expect(ui("#calibrated")).not_to_be_checked()
    expect(ui("#dataPanel")).to_be_hidden()
    expect(ui("#diagnosis")).to_be_hidden()
    ui("#kind").select_option("level")
    ui("#direction").select_option("-1")
    ui("#multiFile").set_input_files({"name": "trial.csv", "mimeType": "text/csv", "buffer": csv.encode()})
    expect(ui("#multiText")).to_have_value(csv)
    ui("#target").fill("640")
    ui("#compare").click()
    expect(ui("#outcome")).to_have_attribute("data-status", "hold")
    denied = export(page, "#exportMulti")
    assert denied["comparison"]["status"] == "hold"
    assert all(row["value"] == "?" for row in denied["comparison"]["channels"])
    ui("#calibrated").check()
    ui("#compare").click()
    expect(ui("#after")).to_contain_text(re.compile("sensor", re.I))
    expect(ui("#after")).not_to_contain_text(re.compile("leitung", re.I))
    record = export(page, "#exportMulti")
    assert record["input"]["text"] == csv and record["input"]["calibrated"]
    assert record["comparison"]["candidates"] == ["sensor"]
    layout(page, "user file")
    ui("#target").fill("527")
    expect(ui("#calibrated")).not_to_be_checked()
    expect(ui("#diagnosis")).to_be_hidden()
    ui("#compare").click()
    expect(ui("#multiError")).not_to_be_empty()
    expect(ui("#dataPanel")).to_be_hidden()
    ui("#target").fill("640")
    ui("#calibrated").check()
    ui("#compare").click()
    expect(ui("#diagnosis")).to_be_visible()
    ui("#multiText").fill(csv.replace("\n600,", "\n599,"))
    expect(ui("#calibrated")).not_to_be_checked()
    expect(ui("#diagnosis")).to_be_hidden()
    ui("#compare").click()
    expect(ui("#multiError")).not_to_be_empty()
    expect(ui("#dataPanel")).to_be_hidden()
    layout(page, "duplicate timestamp")


def single(page):
    ui = page.locator
    tab(page, "signal")
    expect(ui("#source")).to_have_value("switch")
    expect(ui("#fixed")).to_contain_text("639")
    expect(ui("#adaptive")).not_to_be_empty()
    canvas(ui("#series"))
    layout(page, "noise switch")
    report = export(page, "#exportTrace")
    assert report["ar"]["stopAt"] == 639
    for name in ["mix", "null", "periodic"]:
        ui("#source").select_option(name)
        expect(ui("#fixed")).not_to_be_empty()
        expect(ui("#adaptive")).not_to_be_empty()
        export(page, "#exportTrace")
        layout(page, name)
    ui("#source").select_option("own")
    expect(ui("#singleInput")).to_be_visible()
    expect(ui("#singleResults")).to_be_hidden()
    ui("#format").select_option("csv")
    series = page.evaluate("X6Demo.generate('mix')")
    csv = "time,value\n" + "".join(f"{i},{v}\n" for i, v in enumerate(series))
    ui("#singleFile").set_input_files({"name": "single.csv", "mimeType": "text/csv", "buffer": csv.encode()})
    expect(ui("#singleText")).to_have_value(csv)
    ui("#run").click()
    expect(ui("#singleResults")).to_be_visible()
    report = export(page, "#exportTrace")
    assert report["input"] == {"mode": "trace", "format": "csv", "text": csv, "baseline": 512}
    assert len(report["ar"]["events"]) == 3
    layout(page, "custom series")
    ui("#singleText").fill(csv+"1536,NaN\n")
    expect(ui("#singleResults")).to_be_hidden()
    ui("#run").click()
    expect(ui("#singleError")).not_to_be_empty()
    expect(ui("#singleResults")).to_be_hidden()
    layout(page, "invalid series")


def study(page):
    ui = page.locator
    tab(page, "studie")
    expect(ui("#findings")).to_be_visible()
    expect(ui("#gate")).not_to_be_empty()
    expect(ui("#checks .criterion")).to_have_count(6)
    expect(ui("#metrics tbody tr")).to_have_count(8)
    expect(ui("#scenario option")).to_have_count(11)
    baseline = ui("#metrics").inner_text()
    start = ui("#scenario").evaluate("node => node.selectedIndex")
    ui("#scenario").select_option(index=(start + 1) % 11)
    expect(ui("#metrics")).not_to_have_text(baseline)
    ui("#studie summary").click()
    expect(ui("#allRows tbody tr")).to_have_count(11)
    expect(ui("#matrix tbody tr")).to_have_count(7)
    impulse = ui("#matrix").inner_text()
    ui("#testKind").select_option("level")
    expect(ui("#matrix")).not_to_have_text(impulse)
    expect(ui("#real")).not_to_be_empty()
    layout(page, "evidence")
    tab(page, "vergleich")
    expect(ui("#diagnosis")).to_be_hidden()
    expect(ui("#dataPanel")).to_be_hidden()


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
        if request.url.startswith(origin) and request.method == "GET" and "?" not in request.url:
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
        csv = demo(page)
        imports(page, csv)
        single(page)
        study(page)
    finally:
        context.close()
        if errors:
            raise AssertionError((width, errors))
    print(f"PASS NS21–NS30 Chromium {width}x{height}")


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
