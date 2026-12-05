"""Logo u strani: jednobojno za K1 Max i K2 Plus (D15, D23) — nema plana boja, pauze ni CFS-a,
„Izvezi sve“ pravi jedan 3MF bez pauze. Playwright (Chromium), server na K3D_PORT (polazno 9145).

    python -m pytest tests -q
"""
import importlib.machinery
import importlib.util
import os
import re
import sys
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


def _otvori(pw, url):
    b = pw.chromium.launch()
    page = b.new_page(viewport={"width": 1280, "height": 800})
    greske = []
    page.on("pageerror", lambda e: greske.append(str(e)))
    page.on("dialog", lambda d: d.dismiss())
    page.goto(url)
    page.click('.tabs button[data-mode="logo"]')
    page.wait_for_timeout(400)
    return b, page, greske


def _upisi(page, i, v):
    f = page.locator(f'input.lt[data-i="{i}"]')
    f.fill(str(v))
    f.dispatch_event("change")
    page.wait_for_timeout(500)


@pytest.mark.parametrize("extra,osnova,nivo,ocekivano", [
    ("bez", 0.2, 0.4, 1.6), ("magnet", 3, 1.4, 4.4), ("magnet", 2.8, 1, 3.8), ("bez", 1.2, 2, 3.2)])
def test_mera_pregleda_jednaka_3mf(server, extra, osnova, nivo, ocekivano):
    """QA 05.12 S1: strana (polja, čip Mera) pokazuje isti logo kao izvezeni 3MF (D23 minimumi i u pregledu)."""
    url, izvoz = server
    with sync_api.sync_playwright() as pw:
        b, page, greske = _otvori(pw, url)
        page.click(f'[data-k="lextra"] button[data-v="{extra}"]')
        page.wait_for_timeout(300)
        _upisi(page, 0, osnova)
        _upisi(page, 1, nivo)
        polja = [float(page.locator(f'input.lt[data-i="{i}"]').input_value()) for i in (0, 1)]
        assert polja == [max(osnova, 0.6), max(nivo, 1.0)], polja
        z = page.evaluate("LOGO.size[2]")
        assert abs(z - ocekivano) < 0.01, z
        assert f"{ocekivano:.1f}".replace(".", ",") in page.inner_text("#stats")
        pre = set((izvoz / "logo").glob("*.3mf")) if (izvoz / "logo").exists() else set()
        page.click("#export")
        page.wait_for_selector("text=Izvezeno:", timeout=30000)
        assert not greske, greske
        b.close()
    f = (set((izvoz / "logo").glob("*.3mf")) - pre).pop()
    sys.path.insert(0, str(APP))
    from k3d.model3d import mf3
    hi = mf3.open(f).objects[0].verts.max(0)[2]
    assert abs(hi - z) < 0.01, (hi, z)


def test_magnet_deblji_od_osnove_nema_izvoza(server):
    """QA 05.12 S1: džep magneta bez dna → nema fajla; strana kaže zašto i koliku osnovu treba."""
    url, izvoz = server
    with sync_api.sync_playwright() as pw:
        b, page, greske = _otvori(pw, url)
        page.click('[data-k="lextra"] button[data-v="magnet"]')
        _upisi(page, 0, 0.2)
        pre = set((izvoz / "logo").glob("*.3mf")) if (izvoz / "logo").exists() else set()
        page.click("#export")
        page.wait_for_selector("text=2,8 mm", timeout=10000)
        tekst = page.inner_text("body")
        assert "Izvezeno:" not in tekst and "magnet" in tekst.lower()
        assert not greske, greske
        b.close()
    posle = set((izvoz / "logo").glob("*.3mf")) if (izvoz / "logo").exists() else set()
    assert posle == pre


def test_xss_ime_loga_i_svg(server, tmp_path):
    """QA 05.12 K4/B1: ime fajla loga i SVG svog oblika ne izvršavaju JavaScript."""
    url, _ = server
    from PIL import Image
    import io
    buf = io.BytesIO(); Image.new("RGB", (64, 64), "red").save(buf, "PNG")
    ime = '<img src=x onerror="window.__xss1=1">.png'
    svg = ('<svg xmlns="http://www.w3.org/2000/svg"><path d="M0 0 L10 0 L10 10 Z" onclick="window.__xss3=1">'
           '<image href="x" onerror="window.__xss2=1"/><script>window.__xss4=1</script></path></svg>')
    with sync_api.sync_playwright() as pw:
        b, page, greske = _otvori(pw, url)
        page.set_input_files("#logoFile", files=[{"name": ime, "mimeType": "image/png", "buffer": buf.getvalue()}])
        page.wait_for_timeout(800)
        assert ime in page.inner_text(".lname")
        page.click('.tabs button[data-mode="orn"]')
        page.set_input_files("#svgIn", files=[{"name": "zlo.svg", "mimeType": "image/svg+xml", "buffer": svg.encode()}])
        page.wait_for_timeout(1000)
        assert page.evaluate("Array.isArray(O.custom) && O.custom.length > 10")
        page.evaluate("document.querySelectorAll('svg path').forEach(p => p.dispatchEvent(new MouseEvent('click')))")
        page.wait_for_timeout(300)
        assert page.evaluate("[window.__xss1, window.__xss2, window.__xss3, window.__xss4]") == [None] * 4
        assert not greske, greske
        b.close()
