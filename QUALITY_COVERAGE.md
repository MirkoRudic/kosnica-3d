# QUALITY COVERAGE: kosnica-3d

Napravio `vajb-osnova/moduli/qa/popis.py`. Status: OK | NALAZ <id> | NE MOŽE <razlog>. Prazno = nije provereno.
QA nije gotov dok `popis.py <app> --provera` ne prođe. Redove koje skripta ne vidi agent dopiše pre provere.

## SPEC (26)

Za svaki red: radi kako piše, u svakoj varijanti koja se na to odnosi.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 1 | SPEC | 1. Opšte: Prečica „Košnica 3D“ → app u sopstvenom prozoru, ikonica pored sata (Otvori/Ugas | SPECIFICATION.md:10 | NE MOŽE Windows (WebView2 prozor, pystray ikonica) | Mirko: dupli klik na prečicu „Košnica 3D“ na Desktopu → otvori se sopstveni prozor (ne Edge) i ikonica pored sata sa „Otvori“ i „Ugasi“; „Ugasi“ gasi app → ako ne, pošalji snimak ekrana i `data/logs/kosnica-3d_<danas>.log` [korisnik-status] |
| 2 | SPEC | 1. Opšte: X na prozoru → app se ugasi (kao Ugasi). Prečica dok app radi → isti prozor dođe | SPECIFICATION.md:11 | NE MOŽE Windows (X na prozoru, drugi start) | Mirko: dok app radi, ponovo klikni prečicu → isti prozor dođe napred, ne otvori se drugi; zatim X → app se ugasi (ikonica pored sata nestane) → ako ne, pošalji snimak i dnevnik iz `data/logs` [korisnik-status] |
| 3 | SPEC | 1. Opšte: Zaglavlje: režimi **HSW**, **Ornament**, **Kutija**, **Logo**, **Ramovi**; izbor | SPECIFICATION.md:12 | OK | [korisnik-status] t1/t5: 5 režima menjaju se klikom, svi crtaju bez JS greške; K1/K2 menja plan boja (Logo: „pauza“ ↔ „promena… CFS“) i granice (Ramovi greska 290 mm za K1); na 390 tab HSW van ekrana — ponovljen iz prethodnog QA (STATUS P2 #7) |
| 4 | SPEC | 1. Opšte: Svaki režim: 3D prikaz (okretanje mišem), spisak delova za štampu sa preuzimanje | SPECIFICATION.md:13 | NALAZ K8 | [korisnik-status] 3D okretanje mišem radi u svih 5 (kamera se pomera, t10); spisak delova i Izvezi sve postoje; preporuke nisu označene „polazno“, Ramovi bez preporuka; preuzimanje po delu u Ramovima pokreće ceo izvoz — ponovljen iz prethodnog QA |
| 5 | SPEC | 1. Opšte: Podešavanja (zupčanik): tema, štampač, dnevnik, verzija i ažuriranje. | SPECIFICATION.md:14 | NALAZ K5 | [korisnik-status] t7: tema (čuva se posle osvežavanja), štampač, dnevnik (dani, filter, Obriši sa potvrdom), Verzija/Proveri rade na 1280; na 390 odsečeno (K5) |
| 6 | SPEC | 2. HSW (zidna mreža šestougaon: Projekat**: unesem zid (širina × visina) → app ga deli na | SPECIFICATION.md:17 | OK | [korisnik-status] t5/t6: zid 300 × 250 → 120 panela, 12 vrsta, spisak grupisan (A × 6 …); napomena: „jednake panele“ vs. 9 vrsta za 120 × 80 (vidi napomene) |
| 7 | SPEC | 2. HSW (zidna mreža šestougaon: Panel**: jedan panel; klik na ćeliju je uklanja (izrez za | SPECIFICATION.md:18 | OK | [korisnik-status] t6: Panel — klik na ćeliju je uklanja (polygon fill=none 0→1); u Projektu alat „Izrez“ isto (`S.hsw.removed.projekat` ['20,15']), izbor drugog panela ne briše izrez |
| 8 | SPEC | 2. HSW (zidna mreža šestougaon: Elementi**: kuke, polica, čaša, fioka, kutija s poklopcem, | SPECIFICATION.md:19 | OK | [korisnik-status] t5: 18 elemenata (kuka … čep), svaki crta bez dijaloga greške, klizači mera prisutni |
| 9 | SPEC | 2. HSW (zidna mreža šestougaon: Šare (otvori) na ravnim površinama elemenata i kutija. | SPECIFICATION.md:20 | OK | [korisnik-status] t11: Kutija — sve šare i površine (dno, pregrade) bez greške; elementi polica/fioka/kutija/sprej/telefon imaju „Šara na površinama“ |
| 10 | SPEC | 3. Ornament (ukras za jelku): Biram oblik (kugla, jaje, kap, srce, zvezda, jelka, mesec, d | SPECIFICATION.md:23 | OK | [korisnik-status] t5: svih 8 oblika + svoj SVG (srce.svg učitan; prazan SVG → poruka „Oblik iz ovog SVG fajla nije učitan…“), sve šare, Šara po kracima, klizači rebro/ivica |
| 11 | SPEC | 3. Ornament (ukras za jelku): Štampa se ravna mreža, greje se i utiskuje **presom** (čep s | SPECIFICATION.md:24 | OK | [korisnik-status] t5: Prikaz „Presa“ crta čep i kalup (`shots/orn_presa.png`); spisak: Mreža × 2, Čep prese, Kalup prese |
| 12 | SPEC | 3. Ornament (ukras za jelku): Kačenje: kapica, **nosač kapice v8** (mere i istorija: `vajb | SPECIFICATION.md:25 | OK | [korisnik-status] t5: Kapica / Nosač kapice v8 („16 mm · ispuna 100%, bez podrške“) / Šraf (+ Matica sa alkom); tačnost mera v8 je pretpostavka iz STATUS (fizički deo) |
| 13 | SPEC | 3. Ornament (ukras za jelku): Mreža za štampu u malom okviru dole desno; Play pokazuje obl | SPECIFICATION.md:26 | OK | [korisnik-status] `shots/light_1024_orn.png`: „Mreža za štampu“ dole desno; t6: Play pomera klizač 0→1000 (Spajanje → Spojeno) |
| 14 | SPEC | 4. Kutija: Spoljne mere, zid, dno, pregrade; poklopac: bez, nasadni, šarke, klizni, **klik | SPECIFICATION.md:29 | OK | [korisnik-status] t5: poklopci bez/nasadni/šarke/klizni/klik, hvataljke jezičak/dugme/udubljenje — spisak delova se menja |
| 15 | SPEC | 4. Kutija: Zazor (polazno 0,3) i zub klik spoja (0,4–1,6, polazno 1); kod Klik dole desno | SPECIFICATION.md:30 | OK | [korisnik-status] t5: zazor 0,1–0,8 polazno 0,3; zub 0,4–1,6 polazno 1; kod Klik „Presek spoja“ dole desno sa merama (`shots/box_klik.png`) |
| 16 | SPEC | 4. Kutija: Donja traka: spoljne i unutrašnje mere, zapremina, filament, vreme, da li staje | SPECIFICATION.md:31 | OK | [korisnik-status] t5: traka: Mera, Unutra, Zapremina, Filament, Štampa, Ploča (na 1024 „Ploča“ odsečena — deo K1) |
| 17 | SPEC | 5. Logo: Uvezem sliku (PNG, JPG, WEBP, SVG) → app prepozna 1–5 boja i ukloni pozadinu. | SPECIFICATION.md:34 | OK | [korisnik-status] t5: PNG, JPG, WEBP, SVG učitani, pozadina uklonjena, 1–5 boja (logo3.png sa 3 boje → crvena/plava/zelena); pokvaren fajl → poruka; ime sa HTML-om → NALAZ K4 |
| 18 | SPEC | 5. Logo: Svaka boja svoj visinski pojas (debljina i redosled podesivi); prva boja je osnov | SPECIFICATION.md:35 | OK | [korisnik-status] t5: svaka boja svoj red i debljina, strelice menjaju redosled (osnova prelazi na drugu boju), plan visina se menja |
| 19 | SPEC | 5. Logo: Dodatak: magnet (Ø i debljina, upozorenje kad je osnova pretanka), privezak, igla | SPECIFICATION.md:36 | NALAZ K1 | [korisnik-status] t5/t16: magnet/privezak/igla rade; upozorenje „Osnova tanja od magneta“ odsečeno na 1024 i 390 |
| 20 | SPEC | 5. Logo: Plan boja: na kojoj visini K1 pauzira za ručnu promenu, odnosno K2 menja kroz CFS | SPECIFICATION.md:37 | OK | [korisnik-status] t5: K1 „Plan boja · ručna promena … pauza na 3,0 mm“, K2 „Plan boja · CFS … promena na …“ |
| 21 | SPEC | 5. Logo: Napomena o dozvoli vlasnika za tuđi znak. | SPECIFICATION.md:38 | NALAZ K3 | [korisnik-status] nema napomene o dozvoli vlasnika |
| 22 | SPEC | 6. Ramovi (od 0.10.0): Kad izaberem format (9×13 … 20×30, A4, ručno) i položeno/uspravno → | SPECIFICATION.md:41 | OK | [korisnik-status] t1/t4: formati 9×13 … A4, ručno (polja otključana), Položeno/Uspravno, kačenje gore, info ćelija levo/desno/bez (`shots/dark_1280_ram.png`) |
| 23 | SPEC | 6. Ramovi (od 0.10.0): Kad je ram širi od ploče štampača → app ga sama seče na komade (cig | SPECIFICATION.md:42 | NALAZ K1 | [korisnik-status] ram širi od ploče se seče (900 × 150 → 8 crnih + 4 bela 3MF); „ne staje“ (A4 na K1) vidljivo tek pri izvozu; cigle na istoj koloni — ponovljen iz prethodnog QA (STATUS P1 #4) |
| 24 | SPEC | 6. Ramovi (od 0.10.0): Kad kliknem Izvezi → u `data/izvoz/<naziv>_<datum>/` dobijem STL po | SPECIFICATION.md:43 | NALAZ K2 | [korisnik-status] t4/t9: folder `data/izvoz/<naziv>_<datum>/` sa STL po delu, 3MF po ploči, nacrt PNG+PDF; fajlovi ponovo otvoreni (zipfile + trimesh: 3MF scene 1–3 objekta, STL ok); nema izveštaja provere (K2); dijalog „Otvori folder“ → POST /otvori (lažan odgovor); pauza u K1 3MF i lažno „ok“ — ponovljen iz prethodnog QA (STATUS P0 #1, #2) |
| 25 | SPEC | Nije urađeno / nije provereno: Izvoz 3MF za HSW, Ornament, Kutiju i Logo** — dugmad još sa | SPECIFICATION.md:49 | OK | [korisnik-status] t5: HSW/Ornament/Kutija/Logo „Izvezi sve“ i dugme po delu javljaju „U mokapu izvoz nije aktivan“ — kako SPEC kaže za nezavršeno |
| 26 | SPEC | Nije urađeno / nije provereno: Mere HSW (otvor 20, korak 23,6, debljina 8) i svi zazori su | SPECIFICATION.md:50 | NE MOŽE fizička štampa | Mirko: Košnica 3D → HSW → Panel 2 × 2, odštampaj probni komad, šublerom izmeri otvor (20), korak (23,6), debljinu (8); Kutija Klik 0,3/1 — poklopac mora da klikne i ne klati se → pošalji izmerene mere i da li klik drži [korisnik-status] |

## Varijanta (8)

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 27 | Varijanta | Širina prozora 390 / 1024 / 1280+ px |  | NALAZ K5 | [korisnik-status] t1/t2: 390/1024/1280 (i 1600) u svih 5 režima, obe teme, bez JS grešaka, bez vodoravnog klizanja strane; K5 (Podešavanja 390), K9 (1024 zaglavlje, dugo ime), K1 (traka); HSW tab na 390 — ponovljen |
| 28 | Varijanta | Tamna i svetla tema |  | OK | [korisnik-status] t1: tamna i svetla tema u svih 5 režima i na 3 širine; plan HSW koristi CSS promenljive; izbor teme ostaje posle osvežavanja (t7) |
| 29 | Varijanta | Prazno stanje (prvo pokretanje, bez podataka) i puno stanje (mnogo stavki, dugačka imena) |  | NALAZ K9 | [korisnik-status] t11: 61 dan dnevnika × 50 dugih redova — Podešavanja/Dnevnik upotrebljivi (covered prazan); dugo ime loga širi bočnu traku (K9); naziv rama ograničen na 40 znakova |
| 30 | Varijanta | Stari podaci (projekat / podešavanja iz prethodne verzije) posle ažuriranja |  | OK | [korisnik-status] t11: stari/nevažeći ključ teme u localStorage („plava“) ne ruši app (prikaz taman, napomena); stanje projekta se ne čuva (SPEC „Namerno ne radi“) |
| 31 | Varijanta | Spoljni servis nije povezan / ne odgovara / vrati grešku |  | OK | [korisnik-status] t8/t9: lažni /api/update (nova verzija, greška, nema git-a, prekid veze) — traka „Nova verzija“, poruka o grešci, „Provera nije uspela“; server ubijen usred proračuna → „Server ne odgovara…“, posle podizanja radi dalje |
| 32 | Varijanta | Osvežavanje strane i restart app usred posla (stanje se vrati, ništa se ne izgubi ni ne ponovi) |  | OK | [korisnik-status] t9: osvežavanje usred izvoza — izvoz se završi na serveru (folder kompletan, 15 fajlova), ništa se ne ponovi; stanje projekta se gubi po SPEC (UI16, odluka); t8: posle ažuriranja/restarta strana se sama osveži i javi „Ažurirano: 0.12.0“ |
| 33 | Varijanta | Dva zahteva istovremeno (dvoklik, dva prozora, dva posla odjednom) |  | NALAZ K6 | [korisnik-status] dvoklik na Izvezi 3MF → 1 POST (t4), dvoklik na „Ažuriraj“ → 1 POST (t8); ali promena formata tokom izvoza dozvoli drugi izvoz (K6) |
| 34 | Varijanta | Redosled van očekivanog (korisnik odobri / klikne pre nego što prethodni korak završi) |  | NALAZ K6 | [korisnik-status] t13: Izvezi pre kraja proračuna (A4) → server vrati jasnu poruku „Ram je visok 307 mm…“; promena tokom izvoza → K6 |
| 35 | Varijanta | Logo: Ime fajla sa `<`, `&`, `"` u prikazu | dopisano | NALAZ K4 | [korisnik-status] t5 |
| 36 | Varijanta | Ramovi: Upozorenje „ne staje“ vidljivo bez izvoza, na svim širinama | dopisano | NALAZ K1 | [korisnik-status] t3, t13 |
| 37 | Varijanta | Ramovi: Izvoz dok prethodni traje (posle promene formata) | dopisano | NALAZ K6 | [korisnik-status] t14 |
| 38 | Varijanta | Podešavanja: Svaka kontrola na 390 px | dopisano | NALAZ K5 | [korisnik-status] t7 |
| 39 | Varijanta | Ažuriranje: Lažni odgovori: nova verzija / greška / nema git / prekid | dopisano | OK | [korisnik-status] t8 |
| 40 | Varijanta | Ramovi: Server ugašen usred proračuna, pa ponovo podignut | dopisano | OK | [korisnik-status] t9 |
| 41 | Varijanta | Ramovi izvoz: 13×18 položeno K1 (podrazumevano) | dopisano | NALAZ LP1,LP2,LP3,LP7 | [logika-status] 3MF crni/beli: PAUSE z=3,08; 1.0 = 0 GREŠKA, 1.3 = I2 u vazduhu + nema process_settings_1; prednji i zadnji STL nisu watertight. |
| 42 | Varijanta | Ramovi izvoz: 40×40 K2 kačenje, info levo | dopisano | NALAZ LP1,LP2,LP3,LP7 | [logika-status] kao gore; prednji nije watertight. |
| 43 | Varijanta | Ramovi izvoz: 40×40 bez info, K1 ključaonica | dopisano | NALAZ LP1,LP2,LP7 | [logika-status] prednji nije watertight; bez I2 nema GREŠKE „u vazduhu“. |
| 44 | Varijanta | Ramovi izvoz: A4 uspravno K2 | dopisano | OK | [logika-status] `greska()`: „Ram je visok 401 mm, a na K2 Plus staje najviše 340 mm“ — izvoz se ne radi. |
| 45 | Varijanta | Ramovi izvoz: 1500×127 K1 (najšire) | dopisano | NALAZ LP1,LP2,LP3,LP7 | [logika-status] 93 s, 12 crnih + 9 belih 3MF, 24 MB; svi delovi staju; 13 STL nije watertight. |
| 46 | Varijanta | Ramovi izvoz: 1500×150 K2 info desno | dopisano | NALAZ LP2,LP3,LP5,LP7 | [logika-status] 175 s, 11 + 6 3MF, 25 MB; K2 bez pauze (MultiExtruder); profil „DEVIL Generic PLA-Silk“, 225 °C. |
| 47 | Varijanta | Ramovi izvoz: 600×180 K1 (cigle) | dopisano | NALAZ LP2,LP3,LP7 | [logika-status] 64 s; za 600 mm rezovi pred [10,21] / zad [5,15,27] — različiti. |
| 48 | Varijanta | Ramovi: cigle, skeniranje 40–1500 mm | dopisano | NALAZ LP4 | [logika-status] isti rez spreda i pozadi: K1 328 širina (465–1363), K2 82 (914–1281) — isto kao 01.12. |
| 49 | Varijanta | Ramovi: korisna površina u prozoru (3.762 kombinacije, 14 formata) | dopisano | OK | [logika-status] upisani pravougaonik prozora za 13×18 je kraći ~1,1 (položeno) / ~1,4 mm (uspravno), 20×30 ~0,45 mm; kod namerno dozvoljava 1 mm (`W - 1.0`), fotografija ide iza ivice — nije nalaz. |
| 50 | Varijanta | Ramovi: nacrt kad ne uspe (nema matplotlib) | dopisano | NALAZ L4 | [logika-status] izvoz ok:true, bez nacrta, UI i dnevnik ne kažu. |
| 51 | Varijanta | Ramovi: /health dok traje proračun | dopisano | NALAZ L5 | [logika-status] 3 istovremena proračuna 1500 mm: 7/21 health > 1 s. |

## Ruta (0)

Za svaki red: pogrešan ili prazan ulaz, nepostojeći id, ponovljen poziv, tuđa stranica (F9).

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 52 | Ruta | GET /health | dopisano | OK | [logika-status] rute.py: 200 + app/version/pid/label; `/health?x=1` → 404 (statika), UI ga ne zove tako. |
| 53 | Ruta | GET /api/update | dopisano | OK | [logika-status] 200 sa stanjem; bez git-a → poruka „Ažuriranje nije podešeno“ (kod). Iz katalog-a: fetch_fail → ok:false sa porukom. |
| 54 | Ruta | POST /api/update | dopisano | NALAZ L3 | [logika-status] timeout/izuzetak gita → handler pada, nema odgovora ni zapisa u dnevniku; UI ćuti (doUpdate: `p=null`, nema poruke). |
| 55 | Ruta | POST /api/shutdown | dopisano | NALAZ L3 | [logika-status] telo `[1]` → odgovor `{"ok": true}` pa AttributeError, gašenje se ne desi; trag samo u stderr. |
| 56 | Ruta | POST /api/show | dopisano | OK | [logika-status] `{"ok": false}` bez prozora (Linux); ponovljen poziv isto. |
| 57 | Ruta | POST /api/ramovi/proracun | dopisano | OK | [logika-status] nije-JSON → podrazumevani ram; `[1,2]`, `"str"`, `"abc"`, NaN → „Ram nije napravljen“; null/0/−5 → podrazumevano/stegnuto na 40; Infinity → 1500; nepoznat štampač/kačenje/info → podrazumevano. |
| 58 | Ruta | POST /api/ramovi/izvoz | dopisano | NALAZ L1 | [logika-status] dva istovremena poziva sa istim nazivom → isti folder, oba padnu, pokvaren 3MF (Bad CRC-32), polovičan folder. |
| 59 | Ruta | POST /api/ramovi/otvori | dopisano | OK | [logika-status] {} / /etc / `izvoz/../..` → „Folder nije iz izvoza“; broj ili lista → opšta greška (u dnevniku), ništa se ne otvara. |
| 60 | Ruta | nepostojeća ruta / loš Content-Length | dopisano | NALAZ L3 | [logika-status] `/api/nepostoji` → 404 JSON (OK); `Content-Length: abc` → veza zatvorena bez odgovora, trag samo u stderr. |

## Kontrola (29)

Za svaki red: vidljiva i klikabilna (uitest.covered), radi, posle klika stanje sačuvano i posle osvežavanja.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 61 | Kontrola | dugme „K1 Max“ (src.html) | izvor/src.html:173 | OK | [korisnik-status] ne odnosi se: `izvor/src.html` je stari mokap, ne služi se (AGENTS); ista kontrola proverena kao #48 |
| 62 | Kontrola | dugme „K2 Plus“ (src.html) | izvor/src.html:173 | OK | [korisnik-status] ne odnosi se (src.html); vidi #49 |
| 63 | Kontrola | input/file svgIn (src.html) | izvor/src.html:180 | OK | [korisnik-status] ne odnosi se (src.html); vidi #50 |
| 64 | Kontrola | input/file logoFile (src.html) | izvor/src.html:181 | OK | [korisnik-status] ne odnosi se (src.html); vidi #51 |
| 65 | Kontrola | input/range simT (src.html) | izvor/src.html:188 | OK | [korisnik-status] ne odnosi se (src.html); vidi #52 |
| 66 | Kontrola | dugme „$“ (src.html) | izvor/src.html:1442 | OK | [korisnik-status] ne odnosi se (src.html); vidi #53 |
| 67 | Kontrola | input/range ? (src.html) | izvor/src.html:1444 | OK | [korisnik-status] ne odnosi se (src.html); vidi #57 |
| 68 | Kontrola | input/number zw (src.html) | izvor/src.html:1464 | OK | [korisnik-status] ne odnosi se (src.html); vidi #58 |
| 69 | Kontrola | input/number zh (src.html) | izvor/src.html:1465 | OK | [korisnik-status] ne odnosi se (src.html); vidi #59 |
| 70 | Kontrola | input/number ? (src.html) | izvor/src.html:1484 | OK | [korisnik-status] ne odnosi se (src.html); vidi #60 |
| 71 | Kontrola | dugme „Opšte“ (src.html) | izvor/src.html:1645 | OK | [korisnik-status] ne odnosi se (src.html); vidi #61 |
| 72 | Kontrola | dugme „Dnevnik“ (src.html) | izvor/src.html:1645 | OK | [korisnik-status] ne odnosi se (src.html); vidi #62 |
| 73 | Kontrola | dugme „Obriši“ (src.html) | izvor/src.html:1670 | OK | [korisnik-status] ne odnosi se (src.html); vidi #63 |
| 74 | Kontrola | dugme „K1 Max“ (index.html) | static/index.html:226 | OK | [korisnik-status] covered prazan na 1024/1280 (t1); klik vraća K1 i granice; izbor ne preživi osvežavanje (UI16, odluka); na 1024 prelomljen tekst — K9 |
| 75 | Kontrola | dugme „K2 Plus“ (index.html) | static/index.html:226 | OK | [korisnik-status] isto kao #48; K2 menja plan boja u CFS (t5) i rezultat Ramova |
| 76 | Kontrola | input/file svgIn (index.html) | static/index.html:235 | OK | [korisnik-status] t5: svgIn — SVG učitan, prazan SVG → poruka, isti fajl ponovo može (value se briše) |
| 77 | Kontrola | input/file logoFile (index.html) | static/index.html:236 | NALAZ K4 | [korisnik-status] t5: logoFile — PNG/JPG/WEBP/SVG, pokvaren → poruka; ime fajla kao HTML (K4) |
| 78 | Kontrola | input/range simT (index.html) | static/index.html:243 | OK | [korisnik-status] t6: simT/Play — klizač i animacija rade, Play covered prazan |
| 79 | Kontrola | dugme „$“ (index.html) | static/index.html:353 | OK | [korisnik-status] dugme „Ažuriraj“ u traci nove verzije (vv `${esc(L.update)}`): t8 covered prazan, greška → poruka, uspeh → restart i toast |
| 80 | Kontrola | input/number rw (index.html) | static/index.html:1660 | OK | [korisnik-status] t3/t9: rw — otključano samo za „ručno“, menja ram (300 → 477 mm), < 40 se ignoriše |
| 81 | Kontrola | input/number rh (index.html) | static/index.html:1661 | OK | [korisnik-status] t3: rh — isto kao #54 |
| 82 | Kontrola | input/text rnaziv (index.html) | static/index.html:1666 | NALAZ K7 | [korisnik-status] t9: rnaziv — naziv ide u imena fajlova, maxlength 40; navodnik odseče prikaz (K7) |
| 83 | Kontrola | input/range ? (index.html) | static/index.html:1765 | OK | [korisnik-status] t5/t11: klizači (b_*, l_*, size, p_*) menjaju model i oznaku vrednosti |
| 84 | Kontrola | input/number zw (index.html) | static/index.html:1787 | OK | [korisnik-status] t5: zw — 300 cm → 120 panela; < 10 se ignoriše |
| 85 | Kontrola | input/number zh (index.html) | static/index.html:1788 | OK | [korisnik-status] t5: zh — isto |
| 86 | Kontrola | input/number ? (index.html) | static/index.html:1807 | OK | [korisnik-status] t5: debljina sloja loga (.lt) — 1 mm → upozorenje magneta (vidljivost K1) |
| 87 | Kontrola | dugme „Opšte“ (index.html) | static/index.html:1984 | OK | [korisnik-status] t7: tab „Opšte“ u Podešavanjima, covered prazan na 1280 (390 → K5) |
| 88 | Kontrola | dugme „Dnevnik“ (index.html) | static/index.html:1984 | OK | [korisnik-status] t7/t11: tab „Dnevnik“ — dani, filter Greške, pun dnevnik (61 dan) upotrebljiv |
| 89 | Kontrola | dugme „Obriši“ (index.html) | static/index.html:2011 | OK | [korisnik-status] t7: „Obriši“ — 1 stariji dan, potvrda, posle brisanja nestane iz liste i localStorage |

## Dijalog (5)

Za svaki red: otvara se, Cancel ne menja ništa, OK radi, Esc, ništa ga ne pokriva.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 90 | Dijalog | vd.confirm „Obrisati ${fmtNum(old.length“ | izvor/src.html:1684 | OK | [korisnik-status] ne odnosi se (src.html); isti dijalog proveren kao „Obrisati N dana dnevnika?“ u index.html (t7) |
| 91 | Dijalog | vd.confirm „Obrisati projekat?“ | static/index.html:371 | OK | [korisnik-status] ne postoji u app: „Obrisati projekat?“ je samo u komentaru uputstva modula dialog.js (index.html:371) |
| 92 | Dijalog | vd.prompt „Naziv“ | static/index.html:373 | OK | [korisnik-status] ne postoji u app: `vd.prompt("Naziv")` samo u komentaru dialog.js (index.html:373); prompt se nigde ne poziva |
| 93 | Dijalog | vd.confirm „txt.join(“ | static/index.html:1680 | NALAZ K6 | [korisnik-status] t15 (390 px): dijalog posle izvoza — Esc, Odustani i klik van ne zovu /otvori; „Otvori folder“ zove (lažna greška → poruka); covered prazan; tokom izvoza mogu da se pojave dva dijaloga jedan preko drugog (K6) |
| 94 | Dijalog | vd.confirm „Ugasiti Košnicu 3D?“ | static/index.html:2050 | OK | [korisnik-status] t7 (1280 i 390): „Ugasiti Košnicu 3D?“ — Esc i Odustani ne šalju ništa, „Ugasi“ šalje POST /api/shutdown (lažan odgovor); covered prazan; samo gašenje prozora — Windows (#2) |

## Upis (3)

Za svaki red: atomski (tmp + os.replace), pokvaren fajl pri čitanju, istovremeni upis, svi putevi upisa čuvaju sva polja.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 95 | Upis | izvor/build.py:12 open('index.html','w').write(s.replace('/*BASE_CSS*/',b).rep | izvor/build.py:12 | OK | [logika-status] `izvor/build.py` se više ne pokreće (AGENTS: „Ne gradi se više, samo za istoriju“); app ga ne poziva. |
| 96 | Upis | k3d/applog.py:81 crash = open(_dir / "crash.log", "a", encoding="utf-8") | k3d/applog.py:81 | OK | [logika-status] `crash.log` se samo dopisuje (faulthandler, append); pokvaren/nedostupan fajl → `except` i app radi dalje. |
| 97 | Upis | k3d/runlock.py:61 self.path.write_text(f"pid={os.getpid()}\ntime={datetime.now | k3d/runlock.py:61 | NALAZ L5 | [logika-status] RUN.lock: prazan/smeće/bez `time` → `acquire=True` (OK); zaostao lock posle nestanka struje sa živim tuđim PID-om → `acquire=False` do godinu dana (max_age_h=24*365), app tiho izlazi. |

## Spolja (11)

Za svaki red: uspeh, greška, sporo / timeout, neočekivan oblik odgovora; za Claude i katalog odgovora iz QUALITY_ASSURANCE.md.

| # | Vrsta | Stavka | Mesto | Status | Dokaz / nalaz |
|---|---|---|---|---|---|
| 98 | Spolja | k3d/update.py:47 r = subprocess.run([exe, *args], cwd=APP_DIR, capture_output | k3d/update.py:47 | NALAZ L2,L3 | [logika-status] katalog git (upd_katalog.py): ok, nothing, fetch_fail, garbage, empty, local, pull_fail, multi, timeout — `local` gubi prvo slovo prvog fajla (dokazano i pravim git-om); `timeout` → izuzetak iz `apply`, ruta bez odgovora, ništa u dnevniku. |
| 99 | Spolja | k3d/update.py:84 r = subprocess.run([str(py), "-m", "pip", "install", "-q", " | k3d/update.py:84 | NALAZ LP6 | [logika-status] pip_fail → `pip_error: True`, `ok: True`, restart se ipak pokreće, niko ne čita `pip_error` (ponovljen iz prethodnog QA, STATUS Otvoreno 6). |
| 100 | Spolja | k3d/update.py:96 subprocess.Popen([sys.executable, str(APP_DIR / LAUNCHER), " | k3d/update.py:96 | OK | [logika-status] restart (`Popen --restart`) se pokreće samo kad je pull nešto promenio (ok, multi, pip_ok, pip_fail), ne kod nothing/pull_fail/timeout. |
| 101 | Spolja | kosnica3d.pyw:37 with urllib.request.urlopen(URL + "health", timeout=1) as r: | kosnica3d.pyw:37 | NALAZ L5 | [logika-status] health: ispravan → True; drugi app na portu / smeće / prazno / 500 / prekid / sporo (4 s) → False bez izuzetka. Ali dok traje teški proračun /health ne odgovara u 1 s (7 od 21 pokušaja) → drugi start ne nađe app. |
| 102 | Spolja | kosnica3d.pyw:100 subprocess.Popen([exe, f"--app={URL}", f"--user-data-dir={DA | kosnica3d.pyw:100 | NE MOŽE (Windows: Edge/WebView2) | Mirko: u Podešavanjima nema prekidača; pokreni `kosnica3d.pyw --edge` iz `.venv\Scripts\pythonw.exe` → mora da se otvori prozor Edge-a „Košnica 3D“ sa app → ako se ne otvori, pošalji `data/logs/kosnica-3d_<datum>.log`. [logika-status] |
| 103 | Spolja | kosnica3d.pyw:113 req = urllib.request.Request(URL + "api/shutdown", data=json | kosnica3d.pyw:113 | OK | [logika-status] stop_running: greška zahteva se beleži (`log.info`), čeka do 30 s da stari server prestane; spolja.py: sve vrste odgovora bez izuzetka. |
| 104 | Spolja | kosnica3d.pyw:115 urllib.request.urlopen(req, timeout=3).read() | kosnica3d.pyw:115 | OK | [logika-status] isto kao #77 (`urlopen(...).read()` u `try`). |
| 105 | Spolja | kosnica3d.pyw:176 subprocess.Popen(["open", str(p)]) | kosnica3d.pyw:176 | OK | [logika-status] `open` samo na macOS, posle provere da je folder unutar `data/izvoz` (rute.py: /etc, `../..`, 123, lista → odbijeno). |
| 106 | Spolja | kosnica3d.pyw:178 subprocess.Popen(["xdg-open", str(p)]) | kosnica3d.pyw:178 | OK | [logika-status] `xdg-open` samo na Linux-u, ista provera putanje kao #79. |
| 107 | Spolja | kosnica3d.pyw:252 req = urllib.request.Request(URL + "api/show", data=b"{}", h | kosnica3d.pyw:252 | OK | [logika-status] show_running (spolja.py): ok → True; drugi app / smeće / prazno / 500 / prekid / sporo → False, bez izuzetka; tada `open_window()`. |
| 108 | Spolja | kosnica3d.pyw:253 with urllib.request.urlopen(req, timeout=3) as r: | kosnica3d.pyw:253 | OK | [logika-status] isto kao #81. |
| 109 | Spolja | git katalog: ok | dopisano | OK | [logika-status] status behind=2, version 0.11.4; apply changed=True, restart pokrenut. |
| 110 | Spolja | git katalog: nothing | dopisano | OK | [logika-status] apply changed=False, bez restarta. |
| 111 | Spolja | git katalog: fetch_fail | dopisano | OK | [logika-status] status ok:false sa porukom gita. |
| 112 | Spolja | git katalog: garbage (upozorenje pre broja) | dopisano | OK | [logika-status] behind=0, version "" → UI kaže „najnovija“; samo kad git ispiše upozorenje. |
| 113 | Spolja | git katalog: empty | dopisano | OK | [logika-status] behind 0, bez izuzetka. |
| 114 | Spolja | git katalog: local (lokalno izmenjen fajl) | dopisano | NALAZ L2 | [logika-status] `3d/ramovi.py` umesto `k3d/ramovi.py`. |
| 115 | Spolja | git katalog: pull_fail | dopisano | OK | [logika-status] ok:false, bez restarta, poruka u UI. |
| 116 | Spolja | git katalog: multi („multiple branches“) | dopisano | OK | [logika-status] drugi pokušaj posle 3 s uspe (0.11.3 popravka radi). |
| 117 | Spolja | git katalog: timeout/sporo | dopisano | NALAZ L3 | [logika-status] izuzetak iz `apply`, bez odgovora. |
| 118 | Spolja | pip katalog: ok | dopisano | OK | [logika-status] `pip: ok`, pip_error False. |
| 119 | Spolja | pip katalog: greška | dopisano | NALAZ LP6 | [logika-status] ponovljen iz prethodnog QA. |
