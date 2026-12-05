"""Logo je jednobojan (RULES_3D_PRINTING D15, D23; Mirkova odluka 05.12.2026).

3MF Logoa za K1 Max i K2 Plus: jedan objekat, jedan filament, bez pauze / M600 / CFS,
i prolazi najnoviji provera_3mf iz vajb-osnova (ako je repo pored app), inače kopiju u app.

    python -m pytest tests -q
"""
import json
import math
import os
import re
import sys
import zipfile
from pathlib import Path

import pytest

APP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(APP))


def _provera():
    """Najnoviji provera_3mf: vajb-osnova/moduli (VAJB_OSNOVA ili repo pored app), inače kopija u app."""
    for root in [os.environ.get("VAJB_OSNOVA"), APP.parent / "vajb-osnova", Path("/home/claude/vajb-osnova")]:
        if root and (Path(root) / "moduli/model3d/provera_3mf.py").exists():
            # kopija u app uvozi svoj folder kao „model3d“ — izbaciti je iz keša da se učita najnovija
            for k in [k for k in sys.modules if k == "model3d" or k.startswith("model3d.")]:
                del sys.modules[k]
            sys.path.insert(0, str(Path(root) / "moduli"))
            from model3d import provera_3mf
            assert Path(provera_3mf.__file__).resolve() == (Path(root) / "moduli/model3d/provera_3mf.py").resolve()
            return provera_3mf
    from k3d.model3d import provera_3mf
    return provera_3mf


def _krug(cx, cy, r, n=48, cw=False):
    pts = [[cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)] for i in range(n)]
    return pts[::-1] if cw else pts


def _telo(stampac, magnet=True):
    """Tri nivoa kao iz strane (nivo i = sve oblasti ranga ≥ i, pa leži na nivou ispod): osnova (disk),
    prsten sa slovom u sredini, slovo; konture u mm."""
    slovo = [[-8, -10], [8, -10], [8, 10], [-8, 10]]
    return {
        "stampac": stampac, "naziv": "logo test",
        "slojevi": [
            {"t": 3, "konture": [_krug(0, 0, 30)]},
            {"t": 1, "konture": [_krug(0, 0, 26), _krug(0, 0, 20, cw=True), slovo]},
            {"t": 1, "konture": [slovo]},
        ],
        "magnet": {"d": 10, "h": 2} if magnet else None,
    }


@pytest.mark.parametrize("stampac", ["k1", "k2"])
def test_logo_3mf_jednobojan_bez_pauze(tmp_path, stampac):
    from k3d import logo
    rez = logo.izvezi(_telo(stampac), tmp_path)
    assert rez["ok"], rez
    f = tmp_path / rez["fajl"]
    assert f.suffix == ".3mf" and f.exists()
    z = zipfile.ZipFile(f)
    cg = z.read("Metadata/custom_gcode_per_layer.xml").decode() if "Metadata/custom_gcode_per_layer.xml" in z.namelist() else ""
    assert "PAUSE" not in cg.upper() and "M600" not in cg.upper(), cg
    assert not re.search(r'gcode="[^"]+"', cg), cg
    assert "MultiExtruder" not in cg, cg
    s = json.loads(z.read("Metadata/project_settings.config"))
    for k in ("filament_colour", "filament_settings_id", "filament_type"):
        assert len(s[k]) == 1, (k, s[k])            # jedan filament, bez CFS
    ms = z.read("Metadata/model_settings.config").decode()
    assert set(re.findall(r'key="extruder" value="(\d+)"', ms)) <= {"1"}
    for n in z.namelist():                           # nigde u projektu nema pauze ni promene filamenta
        if n.endswith((".config", ".xml", ".model")):
            t = z.read(n).decode("utf-8", "ignore")
            assert 'gcode="PAUSE"' not in t and "M600" not in t, n

    from k3d.model3d import mf3
    p = mf3.open(f)
    assert len(p.objects) == 1 and p.objects[0].name == f.stem   # D13: ime fajla = ime objekta
    hi = p.objects[0].verts.max(0)[2]
    assert abs(hi - 5.0) < 0.05, hi                  # 3 + 1 + 1 mm

    nalazi = _provera().check(f, printer=stampac.upper())
    greske = [m for lvl, m in nalazi if lvl == "GREŠKA"]
    assert not greske, greske
    assert not [m for lvl, m in nalazi if re.search(r"PAUSE|pauz|M600", m, re.I)], nalazi


def test_logo_reljef_najmanje_1mm(tmp_path):
    """D23: reljef iznad osnove najmanje 1,0 mm, i kad strana pošalje tanje."""
    from k3d import logo
    b = _telo("k1", magnet=False)
    b["slojevi"][1]["t"] = 0.4
    rez = logo.izvezi(b, tmp_path)
    from k3d.model3d import mf3
    hi = mf3.open(tmp_path / rez["fajl"]).objects[0].verts.max(0)[2]
    assert hi >= 3 + 1 + 1 - 0.01, hi


def test_sledeca_verzija_ne_prepisuje(tmp_path):
    from k3d import logo
    a = logo.izvezi(_telo("k2", magnet=False), tmp_path)["fajl"]
    b = logo.izvezi(_telo("k2", magnet=False), tmp_path)["fajl"]
    assert a != b and a.endswith("_v1.3mf") and b.endswith("_v2.3mf"), (a, b)


@pytest.mark.parametrize("osnova,magnet", [(3, (20, 5)), (0.2, (10, 2)), (2.6, (10, 2))])
def test_dzep_magneta_bez_dna_nema_fajla(tmp_path, osnova, magnet):
    """QA 05.12 S1: džep magneta (debljina + 0,2) mora da ostavi dno ≥ 0,6 mm (D3: 3 sloja, D8: greška se ne krije).
    Inače izvoz ne pravi fajl i kaže zašto i koliku osnovu treba."""
    from k3d import logo
    b = {"stampac": "k1", "naziv": "magnet", "magnet": {"d": magnet[0], "h": magnet[1]},
         "slojevi": [{"t": osnova, "konture": [[[-20, -20], [20, -20], [20, 20], [-20, 20]]]}]}
    with pytest.raises(ValueError) as e:
        logo.izvezi(b, tmp_path)
    msg = str(e.value)
    potrebno = logo.osnova_min({"d": magnet[0], "h": magnet[1]})
    assert "magnet" in msg.lower() and f"{potrebno:.1f}".replace(".", ",") in msg, msg
    assert not list(tmp_path.glob("*.3mf"))


def test_dzep_magneta_sa_dnom_prolazi(tmp_path):
    from k3d import logo
    assert logo.osnova_min({"d": 10, "h": 2}) == pytest.approx(2.8)
    b = {"stampac": "k1", "naziv": "magnet", "magnet": {"d": 10, "h": 2},
         "slojevi": [{"t": 2.8, "konture": [[[-20, -20], [20, -20], [20, 20], [-20, 20]]]}]}
    assert logo.izvezi(b, tmp_path)["fajl"].endswith("_v1.3mf")


def test_osnova_najmanje_06(tmp_path):
    """Osnova tanja od 0,6 se diže na 0,6 — isto pravilo kao u strani (bandT)."""
    from k3d import logo
    assert logo.debljine([0.2, 0.4, 1.4]) == [0.6, 1.0, 1.4]
