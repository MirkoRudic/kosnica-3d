# Košnica 3D — stanje (05.12.2026)

Verzija **0.12.1**. Računar u radionici `desktop-fk7e7jt`, `C:\Users\zzroz\Desktop\VAJB\kosnica-3d`, port 8801, git klon ovog repoa, ažuriranje iz Podešavanja → Verzija.
Nastavak u novom četu: pročitaj `AGENTS.md`, `SPECIFICATION.md`, ovaj fajl; pravila `vajb-osnova/RULES.md` i `RULES_3D_PRINTING.md`.

## Poslednje urađeno
- 05.12 (0.12.1), QA 05.12 krug 2: **S1** Logo — strana i izvoz računaju debljine istim pravilom (osnova ≥ 0,6, nivo ≥ 1,0; mera u traci = 3MF); džep magneta bez dna ≥ 0,6 → izvoz odbija i kaže koliku osnovu treba. **K4/B1** — ime loga kroz `esc()`, SVG svog oblika bez skripti i `on*`.
- 05.12 (0.12.0), QA 05.12: **Logo jednobojno** (Mirkova odluka, PR1 = D2; D15/D23) — uklonjen plan boja (pauza K1 / CFS K2); oblasti slike su nivoi reljefa ≥ 1,0 mm; nov izvoz 3MF za K1 i K2 (`k3d/logo.py`, `/api/logo/izvoz`): jedan objekat `<naziv>_vN`, jedan filament, bez pauze, džep za magnet, `provera_3mf`. mf3 1.2. Prvi testovi u `tests/` (3MF i Playwright). AGENTS/SPEC: K2 bez CFS-a. Ostali nalazi pregleda 05.12 nisu dirani (ispod).
- 05.12: pregled stanja (QA R20) — izveštaj na vrhu `QUALITY_REPORT.md`, pokrivenost u `QUALITY_COVERAGE.md`.
- 01.12 (0.11.3): update — ponovni pull kad ga prekine istovremena provera.
- 01.12: pregled stanja (QA R20, bez popravki) — nalazi ispod u „Otvoreno“, detalji u `QUALITY_REPORT.md`.
- 01.12 (0.11.2): ponovo pip (pywebview nije bio instaliran, app radila u Edge rezervi).
- 01.12 (0.11.1): ikonica app u traci zadataka i na prozoru (appwindow 1.3), favicon strane (umesto globusa).

- 30.11 (0.11.0): sopstveni prozor (WebView2, P3) umesto Edge --app; X gasi app (P4). pywebview se instalira pri ažuriranju (requirements).
- 27.11 (0.10.1): Ornament crta nosač kapice **v8** (kosa donja strana stepenika 45°, prorez 3,4 × 1) umesto v6. Ukupno 16 mm i stepenik Ø10,5 preuzeti iz v6 — pretpostavka, potvrditi prema `nosac_kukice_v8_FINAL.stl`.
- 26.11 (0.10.0): režim **Ramovi** — HSW ram za fotografiju iz komada (tiple na obodu, potporne kolone, cigle kad je ram širi od ploče, ploča sa lastinim repom). Pravi izvoz: STL po delu, 3MF po ploči (crni/beli) na Mirkovim 3MF-ovima iz `k3d/osnova/`, `provera_3mf`, nacrt PNG+PDF u `data/izvoz/`.
- 24.11: lokalna app (ranije artifact na claude.ai), ažuriranje iz app, ikonica pored sata.
- Režimi HSW, Ornament (nosač kapice, presa), Kutija (klik poklopac sa presekom), Logo (slojevi boja, magnet).

## Odluke
- Lokalna app kao Nadzor i Print (23.11); kasnije i na sajtu radionice (`sajt-radionice-koraci.md`).
- Odvojena od Košnice Print.
- Pravila za modele i štampu su u `RULES_3D_PRINTING.md`; moduli `moduli/model3d/`.

## Otvoreno (redom)
### Iz pregleda stanja 05.12.2026 (potvrđeno; PR1/D2 rešen u 0.12.0)
1. ~~P1 – B1 + K4~~ rešeno u 0.12.1.
2. **P1 – L1 + K6:** dva izvoza Ramova u istoj sekundi → oba padnu, 3MF pokvaren; nema zaključavanja izvoza (server i dugme).
3. **P1 – PR3:** Ramovi: ime 3MF ≠ ime objekta, bez `_vN`, bez kopije u `Desktop\3D` (D13; Nadzor ne nalazi projekat). Logo od 0.12.0 ima ime = objekat i `_vN`, kopije u `Desktop\3D` nema ni tu.
4. **P1 – K3 = PR2 = D1:** nema napomene o dozvoli vlasnika za tuđi znak (SPEC 5, D17).
5. **P1 – K1:** „ne staje na ploču“ u Ramovima odsečeno u traci (`#stats` overflow) i na 1600 px.
6. **P1 – PR4:** restart posle ažuriranja pada „Address already in use“ kad stari server ne odgovori (V2).
7. **P1 – PR5 = L4:** nacrt ne uspe → izvoz javlja uspeh, dnevnik ćuti.
8. **P1 – D5:** Mirko odobrio nosač kapice v9 (01.12), app i dokumenti i dalje v8.
9. **P1 – Logo (nađeno pri popravci 05.12):** primer logoa na 60 mm ima poteze tanje od dizne — `provera_3mf` 1.3 javlja GREŠKU, a ugrađena 1.0 ne (isto kao tačka 2 ispod); D23 podebljanje tankih poteza nije urađeno. Prorez za iglu se u izvozu ne seče.
10. **P2 (provera 05.12, Logo):** sirove engleske poruke API-ja za loš ulaz; F9/B2 važi i za `/api/logo/izvoz`; K1 i K2 izvozi istog loga dele brojač `_vN`; profil „K1 Max 0.12 Ramovi“ sa slojem 0,2 (detalji `qa-out/kosnica-3d/provera-popravki.md`).
11. **P2:** K2 = D4 izveštaj provere ne ide u folder izvoza; PR6 ugrađeni base.css/dialog.js/version.js zastareli (provera.py to ne vidi); PR8 logo i ime u zaglavlju (UI18); L2/L3 update (ime fajla, greške bez odgovora); L5 drugi klik na prečicu tokom proračuna; B2 tuđ Host (localguard); K5 Podešavanja na 390 px; K7 naziv sa navodnikom; K8 „polazno“ se ne vidi; K9 prelom imena štampača na 1024 px; D3, D6–D8; PR7, PR9–PR21 (detalji u `QUALITY_REPORT.md`).

### Iz pregleda stanja 01.12.2026 (dokazano; Ramovi su jedini režim sa izvozom)
1. **P0 – pauza u svakom K1 3MF-u:** osnova `k3d/osnova/ram_k1.3mf` nosi `PAUSE` na z = 3,08 mm (`Metadata/custom_gcode_per_layer.xml`); izvezeni crni i beli 3MF je zadržavaju → štampa stane usred prednjeg/zadnjeg dela i pločice. Lek: `mf3.bez_pauze` (mf3 1.2). **Do popravke: pre štampe obrisati pauzu u Creality Print-u.**
2. **P0 – lažno „ok“ posle izvoza:** u app su `provera_3mf` 1.0 i `mf3` 1.1; provera 1.3 iz vajb-osnova na istim fajlovima javlja GREŠKE (pauza, nema `process_settings_1.config`, nosač I2 počinje u vazduhu). Prebaciti na module 1.3/1.2.
3. **P1 – nosač I2 (`obrni=True`) okrenut:** jezičci klika počinju u vazduhu na z ≈ 2,2 bez podrške (`ramovi.py` ~287–328).
4. **P1 – cigle ne rade:** prednji i zadnji deo se seku na istoj koloni za mnoge širine (K1 465–1363 mm, K2 914–1281 mm); šav drži samo lastin rep ploče (`ramovi.py` ~156–232, `(a+b)//2`).
5. **P1 – K2 osnova je profil „DEVIL Generic PLA-Silk“, 225 °C** (Svi_ukrasi_v13), a ram je od običnog PLA.
6. **P1 – pip greška pri ažuriranju se ne javlja i ne ponavlja** (`update.py` `pip_error` niko ne čita) — tako je pywebview ostao neinstaliran (0.11.2). Važi i za modul `update.py` 1.4.
7. **P2:** STL prednjeg i zadnjeg dela nije vodonepropustan po trimesh-u (ivice sa 4 lica na ivici prozora ploče); krakovi tiple 0,9 mm (D traži ≥1,2; tiple su u v1 pucale); nacrt kotira visinu sa info pločicom (225,4) a traka bez nje (212,4); na 390 px tab HSW je van ekrana; dugme za preuzimanje jednog dela u Ramovima pokreće ceo izvoz; `provera.py` GREŠKA P3 (desni klik) nije u tabeli odstupanja; F9 — tuđa strana može da ugasi app, pokrene ažuriranje ili izvoz (ne može da piše van `data/izvoz`); `update.py` zaglavlje 1.1 (sadržaj ~1.4); `tehnicki_crtez` kopija bez poslednjih ispravki kanona; docstring `kosnica3d.pyw` kaže Edge --app.
Provereno i ispravno: svih 5 režima na 1280 i 390 px bez JS grešaka; 96 kombinacija Ramova (formati, K1/K2, uspravno, info ćelija) se izvozi; delovi staju na ploču; naziv izvoza ne izlazi iz `data/izvoz`; `/otvori` odbija putanje van izvoza.

### Ranije
1. **Izvoz 3MF za HSW, Ornament, Kutiju i Logo** (Ramovi ga imaju od 0.10.0) — isti put: geometrija u Pythonu, osnova iz `k3d/osnova/`, `provera_3mf`.
1a. Ramovi: prvi probni ram odštampati i izmeriti (zazor tipli, ploča 1 mm, šav cigli).
2. Odstupanja od pravila iz `AGENTS.md`: UI12 (O programu, Deinstaliraj, dnevnik u prozoru), L1 (dnevnik strane u `data/logs`), F9, P3, P1, P9, V5, UI1, UI16 (čuvanje projekta), UI17 (Poništi/Ponovi).
3. Probni komadi za potvrdu mera HSW i zazora kutije.
4. Kako se nosač kapice pričvršćuje između presovanih polovina (lepak ili žleb) — nije rešeno.

## Nije provereno
- Nijedan model iz app još nije odštampan.
