# Košnica 3D — pregled stanja (R20), 05.12.2026

> **Dopuna 05.12 (posle pregleda, 0.12.0):** PR1 = D2 rešen po Mirkovoj odluci — Logo se štampa **jednobojno** na K1 Max i K2 Plus (D15/D23): plan boja, pauza i CFS uklonjeni iz strane, nov izvoz 3MF Loga (jedan filament, bez pauze, prolazi `provera_3mf` 1.3 na test telu), AGENTS/SPEC: K2 bez CFS-a. Testovi `tests/test_logo_izvoz.py`, `tests/test_logo_ui.py`. Primer logoa na 60 mm i dalje pada na `provera_3mf` 1.3 zbog poteza tanjih od dizne (D23 podebljanje nije urađeno) — STATUS Otvoreno 9. Svi ostali nalazi su u `STATUS.md` → Otvoreno.

**Pokrivenost 119/119 (OK 78, NALAZ 37, NE MOŽE 4).** Verzija 0.11.3 (`main`, 0545c1d) — kod nepromenjen od pregleda 01.12, pa svi nalazi iz STATUS „Otvoreno“ i dalje važe (LP1–LP7 ponovo izmereni). Nezavršena app → **bez popravki**. Prebačeno iz `vajb-osnova/docs/qa-2026-12-05/`; nalazi su u `STATUS.md` → Otvoreno.

| Nalaza (novih) | P0 | P1 | P2 | Potvrđeno |
|---|---|---|---|---|
| 45 novih + 7 ponovljenih grupa | 0 novih (2 ponovljena: PAUSE z=3,08 u K1 3MF; provera_3mf 1.0 propušta) | 16 | 29 | 15 od 15 (11 uzroka) |

## Potvrđeno (novo)
1. **B1 + K4 (P1)** tuđ sadržaj ide u stranu kao HTML: SVG `<image onerror>` za svoj oblik i ime fajla loga izvršavaju JavaScript u app (index.html:1453 `importNode`, :1808 `${LOGO.name}` bez `esc`).
2. **L1 + K6 (P1)** dva izvoza u istoj sekundi u isti folder → oba padnu, 3MF pokvaren (Bad CRC-32); dugme preuzimanja dela nije zaključano.
3. **PR1 = D2 (P1)** Logo i dalje pravi pauzu (K1) i CFS (K2), a pravilo D15 (04.12) kaže jednobojno, K2 bez CFS — **traži Mirkovu odluku**: Logo jednobojno ili izuzetak u AGENTS.
4. **PR3 (P1)** ime 3MF ≠ ime objekta, nema `_vN`, nema kopije u `Desktop\3D` → Nadzor ne nalazi projekat (D13).
5. **K3 = PR2 = D1 (P1)** napomena o dozvoli vlasnika za tuđi znak (SPEC 5) ne postoji.
6. **K1 (P1)** upozorenje „ne staje na ploču“ u Ramovima odsečeno (overflow) i na 1600 px.
7. **PR4 (P1)** restart posle ažuriranja pada „Address already in use“ (V2).
8. **PR5 = L4 (P1)** nacrt ne uspe → izvoz javlja uspeh, dnevnik ćuti.
9. **D5 (P1)** Mirko odobrio nosač kapice v9 (01.12), app i dokumenti i dalje v8.
10. P2: K2 izveštaj provere ne ide u folder; PR6 moduli ugrađeni u index.html zastareli (base.css 1.0, dialog.js 1.0, version.js 1.1) — `provera.py` to ne vidi; PR8 logo i ime u zaglavlju (UI18).

## P2 (spisak)
L2 update: ime lokalno izmenjenog fajla bez prvog slova (popravljeno u modulu update 1.5); L3 greške update/gašenja bez odgovora; L5 drugi klik na prečicu dok traje proračun; B2 tuđ Host prihvaćen (localguard nije ugrađen — kopirati 1.2); K5 Podešavanja odsečena na 390 px; K7 naziv sa navodnikom; K8 „polazno“ se ne vidi; K9 1024 px prelom imena štampača; D3, D4, D6–D8; PR7, PR9–PR20; PR21 `tehnicki_crtez.py` menjan u moduli/ bez podizanja verzije.

## Za vajb-osnova
- `popis.py` treba da preskače `izvor/` (redovi #35–47, #64 dolaze iz `izvor/src.html`, koji server ne služi).
- `provera.py` ne proverava verzije modula ugrađenih u HTML.

## Proveri ti (QA ovo ne može)

1. **1. Opšte: Prečica „Košnica 3D“ → app u sopstvenom prozoru, ikonica pored sata (Otvori/Ugas** (Windows (WebView2 prozor, pystray ikonica))  
   dupli klik na prečicu „Košnica 3D“ na Desktopu → otvori se sopstveni prozor (ne Edge) i ikonica pored sata sa „Otvori“ i „Ugasi“; „Ugasi“ gasi app → ako ne, pošalji snimak ekrana i `data/logs/kosnica-3d_<danas>.log` [korisnik-status]
2. **1. Opšte: X na prozoru → app se ugasi (kao Ugasi). Prečica dok app radi → isti prozor dođe** (Windows (X na prozoru, drugi start))  
   dok app radi, ponovo klikni prečicu → isti prozor dođe napred, ne otvori se drugi; zatim X → app se ugasi (ikonica pored sata nestane) → ako ne, pošalji snimak i dnevnik iz `data/logs` [korisnik-status]
3. **Nije urađeno / nije provereno: Mere HSW (otvor 20, korak 23,6, debljina 8) i svi zazori su** (fizička štampa)  
   Košnica 3D → HSW → Panel 2 × 2, odštampaj probni komad, šublerom izmeri otvor (20), korak (23,6), debljinu (8); Kutija Klik 0,3/1 — poklopac mora da klikne i ne klati se → pošalji izmerene mere i da li klik drži [korisnik-status]
4. **kosnica3d.pyw:100 subprocess.Popen([exe, f"--app={URL}", f"--user-data-dir={DA** ((Windows: Edge/WebView2))  
   u Podešavanjima nema prekidača; pokreni `kosnica3d.pyw --edge` iz `.venv\Scripts\pythonw.exe` → mora da se otvori prozor Edge-a „Košnica 3D“ sa app → ako se ne otvori, pošalji `data/logs/kosnica-3d_<datum>.log`. [logika-status]

---

# Košnica 3D — pregled stanja (R20), 01.12.2026

Verzija 0.11.3 (099eadc). App je nezavršena (izvoz radi samo u režimu Ramovi), pa je urađen samo pregled, **bez popravki**. Nalazi su poređani u `STATUS.md` → Otvoreno.

| Pregledača | Nalaza (dokazanih) | P0 | P1 | P2 |
|---|---|---|---|---|
| 2 (logika i bezbednost; korisnik i pravila) | 19, posle spajanja ponavljanja 14 | 2 | 4 | 8 |

Glavno: svaki K1 3MF iz Ramova nosi pauzu na z = 3,08 mm iz Mirkove osnove (proveren sadržaj `ram_k1.3mf`), a ugrađena `provera_3mf` 1.0 posle izvoza javlja da je sve u redu — provera 1.3 iz vajb-osnova to i još dve GREŠKE vidi. Prvi korak pri nastavku: module `model3d` podići na 1.3/1.2 i ukloniti pauzu iz osnove (`mf3.bez_pauze`).

Provereno i ispravno: svih 5 režima na 1280 i 390 px bez JS grešaka; 96 kombinacija Ramova se izvozi bez izuzetka; delovi staju na ploču; putanje izvoza su bezbedne.

Nije provereno: Creality Print i štampa, Windows prozor. Skripte i snimci pregleda su ostali u oblaku (nisu u repou).
