"""Košnica 3D - Logo kao jednobojni reljef (RULES_3D_PRINTING D15, D23; Mirkova odluka 05.12.2026).

Oba štampača (K1 Max, K2 Plus) štampaju jednom bojom: nema pauze, M600 ni CFS-a. Logo se čita po
reljefu: osnova, pa nivoi iznad nje, svaki najmanje 1,0 mm (D23). Nivoe pravi strana iz boja slike
(svaka oblast slike = jedan nivo visine) i šalje konture u mm; ovde se pravi telo i 3MF.

    from k3d import logo
    logo.izvezi({"stampac": "k1", "naziv": "logo", "slojevi": [{"t": 3, "konture": [[[x, y], ...], ...]}, ...],
                 "magnet": {"d": 10, "h": 2}}, folder)
    -> {"ok", "fajl", "folder", "provera": [(nivo, poruka)], "greske", "proveri"}
"""
from __future__ import annotations

import re
import threading
from functools import reduce
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, FillRule, Manifold

VERSION = "1.1"
STAMPACI = {"k1": 300.0, "k2": 350.0}
OSNOVA = {"k1": "ram_k1.3mf", "k2": "ram_k2.3mf"}
MIN_RELJEF = 1.0                # D23: izdignuto najmanje 1,0 mm (5 slojeva po 0,2)
MIN_OSNOVA = 0.6                # osnova najmanje 3 sloja (D3)
ZAZOR_MAGNETA = 0.2             # džep = magnet + 0,2 (isto što strana prikazuje)
MIN_DNO = 0.6                   # iznad džepa magneta ostaje najmanje 3 sloja (D3, D10); ista pravila u strani
IVICA = 5.0
PODESAVANJA = dict(layer_height="0.2", wall_loops="3", sparse_infill_density="20%",
                   enable_support="0", ironing_type="top")   # D23: ironing gornje površine
_LOCK = threading.Lock()


def _naziv(s):
    n = re.sub(r"[^\w-]+", "_", str(s or ""), flags=re.UNICODE).strip("_")[:40]
    return n or "logo"


def _mm(x):
    return f"{x:.1f}".replace(".", ",")


def debljine(t):
    """Stvarne debljine nivoa: osnova ≥ MIN_OSNOVA, ostali ≥ MIN_RELJEF (strana: bandT, isto pravilo)."""
    return [round(max(float(x or 0), MIN_RELJEF if i else MIN_OSNOVA), 3) for i, x in enumerate(t)]


def osnova_min(magnet):
    """Najtanja osnova za džep magneta: debljina + zazor + dno (strana: logoOsnovaMin, isto pravilo)."""
    if not magnet or float(magnet.get("d") or 0) <= 0 or float(magnet.get("h") or 0) <= 0:
        return MIN_OSNOVA
    return round(max(MIN_OSNOVA, float(magnet["h"]) + ZAZOR_MAGNETA + MIN_DNO), 3)


def provera_magneta(osnova, magnet):
    """Poruka kad džep magneta ne ostavlja dno (izvoz se tada ne radi, D8), inače None."""
    treba = osnova_min(magnet)
    if osnova + 1e-6 >= treba:
        return None
    return (f"Džep za magnet ({_mm(float(magnet['h']) + ZAZOR_MAGNETA)} mm) ne ostavlja dno: osnova je "
            f"{_mm(osnova)} mm, a treba najmanje {_mm(treba)} mm (dno {_mm(MIN_DNO)} mm iznad magneta). "
            f"Podigni osnovu na {_mm(treba)} mm ili uzmi tanji magnet.")


def telo(slojevi, magnet=None):
    """Manifold iz nivoa (odozdo): osnova debljine t[0], svaki sledeći nivo ≥ MIN_RELJEF."""
    delovi, z = [], 0.0
    tt = debljine([s.get("t") for s in slojevi])
    if magnet and tt:
        msg = provera_magneta(tt[0], magnet)
        if msg:
            raise ValueError(msg)
    for i, s in enumerate(slojevi):
        t = tt[i]
        petlje = [np.asarray(k, dtype=float) for k in s.get("konture") or [] if len(k) >= 3]
        if not petlje:
            continue
        cs = CrossSection(petlje, FillRule.EvenOdd)
        if cs.area() <= 0:
            continue
        delovi.append(Manifold.extrude(cs, t).translate((0, 0, z)))
        z += t
    if not delovi:
        raise ValueError("Logo nema oblik za štampu.")
    m = reduce(lambda a, b: a + b, delovi)
    if magnet and float(magnet.get("d") or 0) > 0 and float(magnet.get("h") or 0) > 0:
        b = m.bounding_box()
        d, h = float(magnet["d"]) + ZAZOR_MAGNETA, float(magnet["h"]) + ZAZOR_MAGNETA
        dzep = Manifold.cylinder(h + 0.01, d / 2, d / 2, 64).translate(((b[0] + b[3]) / 2, (b[1] + b[4]) / 2, -0.01))
        m = m - dzep
    return m


def izvezi(body, folder, osnova_dir=None):
    """Jedan 3MF `<naziv>_vN.3mf` (ime fajla = ime objekta, D13) na Mirkovoj osnovi, bez pauze, jedan filament."""
    from .model3d import mf3, provera_3mf
    stampac = "k2" if body.get("stampac") == "k2" else "k1"
    bed = STAMPACI[stampac]
    m = telo(body.get("slojevi") or [], body.get("magnet"))
    b = m.bounding_box()
    w, h = b[3] - b[0], b[4] - b[1]
    if w > bed - 2 * IVICA or h > bed - 2 * IVICA:
        raise ValueError(f"Logo ({w:.0f} × {h:.0f} mm) ne staje na ploču {bed:.0f} mm.")
    m = m.translate((bed / 2 - (b[0] + b[3]) / 2, bed / 2 - (b[1] + b[4]) / 2, -b[2]))
    me = m.to_mesh()
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    naziv = _naziv(body.get("naziv"))
    with _LOCK:
        n = 1 + max([int(x.stem.rsplit("_v", 1)[1]) for x in folder.glob(f"{naziv}_v*.3mf")
                     if x.stem.rsplit("_v", 1)[1].isdigit()] or [0])
        ime = f"{naziv}_v{n}"
        p = mf3.open(Path(osnova_dir or Path(__file__).resolve().parent / "osnova") / OSNOVA[stampac])
        p.postavi_objekte([(ime, np.asarray(me.vert_properties[:, :3]), np.asarray(me.tri_verts))])
        for f in [f for f in p.files if f.startswith("Metadata/plate_") and f.endswith(".json")]:
            del p.files[f]
        mf3.bez_pauze(p)                     # D15: osnova K1 nosi PAUSE, K2 „MultiExtruder“
        mf3.podesi(p, **PODESAVANJA)
        for k in ("filament_colour", "filament_settings_id", "filament_type", "filament_colour_type"):
            if isinstance(p.settings.get(k), list) and len(p.settings[k]) > 1:
                p.settings[k] = p.settings[k][:1]
        p.save(folder / f"{ime}.3mf")
    nalazi = provera_3mf.check(folder / f"{ime}.3mf", printer=stampac.upper())
    greske = [msg for lvl, msg in nalazi if lvl == "GREŠKA"]
    return {"ok": not greske, "fajl": f"{ime}.3mf", "folder": str(folder), "provera": nalazi,
            "greske": greske, "proveri": [msg for lvl, msg in nalazi if lvl == "PROVERI"],
            "mera": [round(w, 1), round(h, 1), round(b[5] - b[2], 2)]}
