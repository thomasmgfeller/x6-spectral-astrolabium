# SPDX-License-Identifier: Apache-2.0
"""Browser smoke test for Causal Lab. Run with python3 test_browser.py.

Requires Python Playwright and its Chromium, or CHROMIUM=/path/to/chromium.
Only loopback assets are served. Reports stay in a temporary directory.
"""
import json
import os
import random
import subprocess
import re
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parent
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
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(ROOT))) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield "http://127.0.0.1:%d/" % server.server_port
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


def download(page, selector):
    with page.expect_download() as pending:
        page.locator(selector).click()
    d = pending.value
    assert d.suggested_filename.endswith(".json") and not d.failure()
    subprocess.run(["node", str(ROOT / "replay.js"), str(d.path())],
                   check=True, stdout=subprocess.DEVNULL)
    report = json.loads(d.path().read_text(encoding="utf-8-sig"))
    assert report["schema"] == "x6.causal-lab/1"
    assert report["area"] == ("signal" if selector == "#saveSignal" else "bridges")
    return report


def csv_example():
    rnd = random.Random(617)
    values = [round(rnd.gauss(0, 1), 5) for _ in range(256)]
    values[175] = 14
    return "Zeit,Wert\n" + "".join(f"{i},{x}\n" for i, x in enumerate(values))


def signals(page):
    ui = page.locator
    rows = ui("#events button")
    expect(ui("#signal")).to_be_visible()
    expect(ui("#baseline")).to_have_value("128")
    expect(ui("#source")).to_have_value("mix")
    expect(ui("#trace")).to_be_visible()
    expect(rows).to_have_count(3)
    expect(ui("#total")).to_have_text("2 laut · 1 leise")
    assert ui("#trace").evaluate(
        "c => c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(x => x !== 0)"
    )
    layout(page, "mixed demo")
    full = ui("#range").inner_text()
    rows.nth(1).click()
    expect(ui("#full")).to_be_visible()
    assert ui("#range").inner_text() != full
    ui("#full").click()
    expect(ui("#range")).to_have_text(full)
    mix = download(page, "#saveSignal")
    assert mix["guard"]["ok"] and mix["baseline"] == 128
    assert [(e["kind"], e["start"]) for e in mix["observation"]["events"]] == [
        ("impulse", 184), ("level", 314), ("impulse", 544)
    ]

    ui("#source").select_option("null")
    ui("#analyse").click()
    expect(ui("#events button:visible")).to_have_count(0)
    expect(ui("#message")).to_contain_text("Keine Meldung")
    assert download(page, "#saveSignal")["observation"]["events"] == []
    layout(page, "noise only")

    ui("#source").select_option("noise")
    ui("#analyse").click()
    expect(ui("#events button:visible")).to_have_count(0)
    expect(ui("#message")).to_contain_text(re.compile("Abhängigkeit|Korrelation"))
    noise = download(page, "#saveSignal")
    assert noise["observation"] is None and not noise["guard"]["ok"] and noise["reasons"]
    layout(page, "correlated noise")

    ui("#source").select_option("own")
    expect(ui("#ownRow")).to_be_visible()
    ui("#format").select_option("csv")
    csv = csv_example()
    ui("#file").set_input_files({"name": "test.csv", "mimeType": "text/csv", "buffer": csv.encode()})
    expect(ui("#samples")).to_have_value(csv)
    expect(ui("#independent")).not_to_be_checked()
    ui("#analyse").click()
    expect(ui("#events button:visible")).to_have_count(0)
    expect(ui("#message")).to_contain_text("Enthaltung")
    hold = download(page, "#saveSignal")
    assert hold["conditionsConfirmed"] is False and hold["guard"]["ok"]
    assert hold["observation"] is None and hold["reasons"]
    ui("#independent").check()
    expect(ui("#saveSignal")).to_be_disabled()
    ui("#analyse").click()
    expect(rows).to_have_count(1)
    expect(rows.first).to_be_visible()
    layout(page, "CSV")
    report = download(page, "#saveSignal")
    assert report["conditionsConfirmed"] is True and report["source"] == "own"
    assert report["baseline"] == 128 and report["times"] == list(range(256))
    assert report["values"][175] == 14 and report["observation"]["events"][0]["start"] == 175

    lines = csv.splitlines()
    for i in range(135, 238, 15):
        lines[i + 1] = f"{i},-13"
    ui("#samples").fill("\n".join(lines))
    expect(ui("#independent")).not_to_be_checked()
    ui("#independent").check()
    ui("#analyse").click()
    expect(rows).to_have_count(6)
    ui("#next").click()
    expect(rows).to_have_count(2)
    expect(ui("#next")).to_be_disabled()
    expect(rows.last).to_contain_text("225")
    ui("#prev").click()
    expect(ui("#prev")).to_be_disabled()
    expect(rows.first).to_contain_text("135")

    ui("#samples").fill(csv.replace("175,14", "175,NaN"))
    ui("#independent").check()
    ui("#analyse").click()
    expect(ui("#message")).to_contain_text("177")
    expect(ui("#events button:visible")).to_have_count(0)
    expect(ui("#saveSignal")).to_be_disabled()
    layout(page, "CSV invalid")


def bridges(page):
    ui = page.locator
    ui('nav a[href="#modell"]').click()
    expect(ui("#modell")).to_be_visible()
    expect(ui("#signal")).to_be_hidden()
    expect(ui("#edges select")).to_have_count(6)
    layout(page, "bridges")

    def state():
        return "".join(ui("#edges select").evaluate_all("nodes => nodes.map(el => el.value)"))

    ui("#example").select_option("11?1??")
    expect(ui("#verdict")).to_contain_text(re.compile("Widerspr|unvereinbar", re.I))
    expect(ui("#changes")).to_be_hidden()
    conflict = download(page, "#saveModel")
    assert conflict["change"] is None and conflict["result"]["conflict"] == [0, 1, 3]
    layout(page, "graph conflict")
    ui("#example").select_option("??????")
    assert state() == "??????"
    ui("#dictate summary").click()
    example = ui("#statement").input_value()
    ui("#statement").fill("AB besteht. BA fehlt.")
    ui("#translate").click()
    expect(ui("#adopt")).to_be_hidden()
    expect(ui("#review")).not_to_be_empty()
    ui("#statement").fill(example)
    ui("#translate").click()
    expect(ui("#adopt")).to_be_visible()
    assert state() == "??????"
    layout(page, "language preview")
    ui("#adopt").click()
    assert state() == "1??1??"
    expect(ui("#question")).to_contain_text(re.compile("B[– -]?D"))
    ui("#question").get_by_role("button", name="Ja", exact=True).click()
    assert state() == "1??11?"
    expect(ui("#verdict")).to_have_text("Grenze verletzt")
    ui("#remove").select_option("2")
    ui("#add").select_option("2")
    expect(ui("#effect")).to_contain_text("Nicht überall zulässig")
    ui("#suggest").click()
    expect(ui("#effect")).to_contain_text("Grenze eingehalten")
    assert state() == "1??11?"
    ui("#changes summary").click()
    expect(ui("#counter li")).to_have_count(1)
    layout(page, "intervention")
    star = download(page, "#saveModel")
    assert star["origin"]["state"] == "1??1??" and star["state"] == state()
    assert star["history"] == [{"edge": "BD", "from": "?", "to": "1"}]
    assert star["result"]["status"] == "fail" and star["change"]["status"] == "pass"
    ui("#example").select_option("001?1?")
    ui("#suggest").click()
    assert state() == "001?1?"
    alt = download(page, "#saveModel")
    assert alt["state"] == state() and alt["origin"] is None and alt["history"] == []
    assert alt["result"]["status"] == "open"
    assert alt["change"]["valid"] == 2 and not alt["change"]["invalid"]
    assert [row["status"] for row in alt["change"]["rows"]] == ["pass", "pass"]
    layout(page, "multiple worlds")
    ui("#example").select_option("1??1??")
    ui("#question").get_by_role("button", name="Nein", exact=True).click()
    assert state() == "1??10?"
    expect(ui("#verdict")).to_have_text("Grenze eingehalten")
    ui('nav a[href="#nachweis"]').click()
    expect(ui("#nachweis")).to_be_visible()
    expect(ui("#nachweis table tbody tr")).to_have_count(3)
    layout(page, "evidence")


def run_size(browser, origin, width, height):
    mobile = width <= 768
    context = browser.new_context(
        viewport={"width": width, "height": height},
        is_mobile=mobile, has_touch=mobile, device_scale_factor=2 if mobile else 1,
        accept_downloads=True, locale="de-CH",
    )
    errors = []

    def local_only(route):
        if route.request.url.startswith(origin):
            route.continue_()
        else:
            errors.append("unexpected request " + route.request.url)
            route.abort()

    context.route("**/*", local_only)
    page = context.new_page()
    page.set_default_timeout(5000)
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("response", lambda r: errors.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    try:
        page.goto(origin + "index.html")
        signals(page)
        bridges(page)
    finally:
        context.close()
        if errors:
            raise AssertionError((width, errors))
    print(f"PASS Causal Lab Chromium {width}x{height}")


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O")
    with serve() as origin, TemporaryDirectory() as temp, sync_playwright() as api:
        browser = api.chromium.launch(executable_path=os.getenv("CHROMIUM"), downloads_path=temp)
        try:
            for width, height in SIZES:
                run_size(browser, origin, width, height)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
