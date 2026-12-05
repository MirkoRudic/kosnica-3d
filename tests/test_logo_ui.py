"""Logo u strani: jednobojno za K1 Max i K2 Plus (D15, D23) — nema plana boja, pauze ni CFS-a,
„Izvezi sve“ pravi jedan 3MF bez pauze. Playwright (Chromium), server na K3D_PORT (polazno 9145).

    python -m pytest tests -q
"""
import importlib.machinery
import importlib.util
import os
import re
import threading
import zipfile
from pathlib import Path

import pytest

APP = Path(__file__).resolve().parents[1]
PORT = int(os.environ.get("K3D_TEST_PORT", "9145"))
sync_api = pytest.importorskip("playwright.sync_api")


@pytest.fixture(scope="module")
def server(tmp_path_factory):
    os.environ["K3D_PORT"] = str(PORT)
    loader = importlib.machinery.SourceFileLoader("kosnica3d_test", str(APP / "kosnica3d.pyw"))
    spec = importlib.util.spec_from_loader("kosnica3d_test", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    mod.IZVOZ = tmp_path_factory.mktemp("izvoz")
    srv = mod.make_server(lambda keep_window=False: None)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{PORT}/", mod.IZVOZ
    srv.shutdown()
    srv.server_close()


@pytest.mark.parametrize("stampac", ["k1", "k2"])
def test_logo_jednobojno_u_strani(server, stampac):
    url, izvoz = server
    with sync_api.sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page(viewport={"width": 1280, "height": 800})
        greske = []
        page.on("pageerror", lambda e: greske.append(str(e)))
        page.goto(url)
        page.click('.tabs button[data-mode="logo"]')
        page.click(f'#printer button[data-v="{stampac}"]')
        page.wait_for_timeout(500)
        assert page.locator("#planbox").count() == 0
        tekst = page.inner_text("body")
        for zabranjeno in ("CFS", "Plan boja", "pauza", "Promene filamenta", "Broj boja"):
            assert zabranjeno not in tekst, zabranjeno
        page.click("#export")
        page.wait_for_selector("text=Izvezeno:", timeout=30000)
        assert not greske, greske
        b.close()
    f = sorted((izvoz / "logo").glob("*.3mf"), key=lambda p: p.stat().st_mtime)[-1]
    z = zipfile.ZipFile(f)
    cg = z.read("Metadata/custom_gcode_per_layer.xml").decode()
    assert not re.search(r'gcode="[^"]+"', cg) and "M600" not in cg, cg
