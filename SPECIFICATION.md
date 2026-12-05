# Košnica 3D — specifikacija

Šta app radi iz ugla korisnika. Svaka izmena ponašanja prvo se upiše ovde, pa u kod.
Oblik: **kad uradim X → desi se Y**. Tehnika u `AGENTS.md`, gde smo stali u `STATUS.md`, pravila za modele `vajb-osnova/RULES_3D_PRINTING.md`.

## Svrha
Pravljenje modela za 3D štampu u radionici Ožiljak bez CAD programa: biram vrstu projekta, menjam mere klizačima, vidim model uživo, dobijem fajl za Creality Print sa podešavanjima. Štampači K1 Max (300 mm) i K2 Plus (350 mm); oba štampaju jednom bojom, bez CFS-a (RULES_3D D15).

## 1. Opšte
- Prečica „Košnica 3D“ → app u sopstvenom prozoru, ikonica pored sata (Otvori/Ugasi).
- X na prozoru → app se ugasi (kao Ugasi). Prečica dok app radi → isti prozor dođe napred.
- Zaglavlje: režimi **HSW**, **Ornament**, **Kutija**, **Logo**, **Ramovi**; izbor štampača (K1/K2) menja granice ploče i osnovu 3MF-a.
- Svaki režim: 3D prikaz (okretanje mišem), spisak delova za štampu sa preuzimanjem po delu i „Izvezi sve“, preporuke štampe po delu i materijalu (PLA, PETG, ASA, Silk) označene „polazno“, težina i procena.
- Podešavanja (zupčanik): tema, štampač, dnevnik, verzija i ažuriranje.

## 2. HSW (zidna mreža šestougaonih ćelija)
- **Projekat**: unesem zid (širina × visina) → app ga deli na jednake panele koji staju na ploču izabranog štampača; spisak štampe grupisan.
- **Panel**: jedan panel; klik na ćeliju je uklanja (izrez za utičnicu).
- **Elementi**: kuke, polica, čaša, fioka, kutija s poklopcem, držači alata, kalem filamenta, traka, namotač kablova — svaki sa podesivim merama.
- Šare (otvori) na ravnim površinama elemenata i kutija.

## 3. Ornament (ukras za jelku)
- Biram oblik (kugla, jaje, kap, srce, zvezda, jelka, mesec, dijamant ili svoj SVG) i šaru (saće, pletivo, krugovi, voronoi, spirala…), debljinu rebra i ivice.
- Štampa se ravna mreža, greje se i utiskuje **presom** (čep sa rukohvatom + kalup), pa se spoje dve polovine.
- Kačenje: kapica, **nosač kapice v8** (mere i istorija: `vajb-osnova/models/ukrasi-za-jelku/`) ili šraf.
- Mreža za štampu u malom okviru dole desno; Play pokazuje oblikovanje i spajanje.

## 4. Kutija
- Spoljne mere, zid, dno, pregrade; poklopac: bez, nasadni, šarke, klizni, **klik**; hvataljka: jezičak, dugme, udubljenje.
- Zazor (polazno 0,3) i zub klik spoja (0,4–1,6, polazno 1); kod Klik dole desno presek spoja sa merama.
- Donja traka: spoljne i unutrašnje mere, zapremina, filament, vreme, da li staje na ploču.

## 5. Logo
- Logo se štampa **jednom bojom** na oba štampača (Mirkova odluka 05.12.2026, RULES_3D D15/D23): nema pauze, promene filamenta ni CFS-a; čita se po reljefu.
- Uvezem sliku (PNG, JPG, WEBP, SVG) → app prepozna 1–5 oblasti po bojama slike i ukloni pozadinu.
- Svaka oblast je svoj nivo reljefa (debljina i redosled podesivi); prvi nivo je osnova (najmanje 0,6 mm), svaki sledeći najmanje 1,0 mm (D23). Kad upišem manje, polje pokaže stvarnu debljinu, a mera u traci je ista kao u izvezenom fajlu.
- Dodatak: magnet (Ø i debljina; džep Ø+0,2 × debljina+0,2 se useče u izvozu), privezak, igla. Kad iznad džepa ne ostaje dno od 0,6 mm (osnova < debljina magneta + 0,8) → crveni čip „Osnova tanja od magneta, min X mm“, a Izvezi sve ne pravi fajl nego kaže koliku osnovu treba (ili tanji magnet).
- Kad kliknem Izvezi sve (ili preuzimanje dela) → u `data/izvoz/logo/` dobijem jedan 3MF `<naziv>_vN` (ime fajla = ime objekta) na Mirkovoj osnovi za izabrani štampač: jedan filament, bez pauze, sloj 0,2, ironing gornje površine; rezultat provere u poruci, „Otvori folder“.
- Napomena o dozvoli vlasnika za tuđi znak.

## 6. Ramovi (od 0.10.0)
- Kad izaberem format (9×13 … 20×30, A4, ručno) i položeno/uspravno → vidim HSW ram sa pločom za fotografiju, kačenjem gore i info ćelijom dole.
- Kad je ram širi od ploče štampača → app ga sama seče na komade (cigle, lastin rep); kad je viši nego što staje → javlja da ne staje.
- Kad kliknem Izvezi → u `data/izvoz/<naziv>_<datum>/` dobijem STL po delu, 3MF po ploči (crni i beli filament) spreman za Creality Print, izveštaj provere i nacrt; app otvara folder.

## Namerno ne radi
- Ne čuva stanje projekta između pokretanja (otvoreno, UI16).

## Nije urađeno / nije provereno
- **Izvoz 3MF za HSW, Ornament i Kutiju** — dugmad još samo javljaju „U mokapu izvoz nije aktivan“ (Ramovi i Logo imaju izvoz). Plan: 3MF sa podešavanjima kroz `moduli/model3d/mf3.py`, provera `provera_3mf.py`, ime objekta = ime dela (Nadzor ga tako nalazi).
- Mere HSW (otvor 20, korak 23,6, debljina 8) i svi zazori su polazni — potvrđuju se probnim komadom.
