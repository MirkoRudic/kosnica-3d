# Košnica 3D — pregled stanja (R20), 01.12.2026

Verzija 0.11.3 (099eadc). App je nezavršena (izvoz radi samo u režimu Ramovi), pa je urađen samo pregled, **bez popravki**. Nalazi su poređani u `STATUS.md` → Otvoreno.

| Pregledača | Nalaza (dokazanih) | P0 | P1 | P2 |
|---|---|---|---|---|
| 2 (logika i bezbednost; korisnik i pravila) | 19, posle spajanja ponavljanja 14 | 2 | 4 | 8 |

Glavno: svaki K1 3MF iz Ramova nosi pauzu na z = 3,08 mm iz Mirkove osnove (proveren sadržaj `ram_k1.3mf`), a ugrađena `provera_3mf` 1.0 posle izvoza javlja da je sve u redu — provera 1.3 iz vajb-osnova to i još dve GREŠKE vidi. Prvi korak pri nastavku: module `model3d` podići na 1.3/1.2 i ukloniti pauzu iz osnove (`mf3.bez_pauze`).

Provereno i ispravno: svih 5 režima na 1280 i 390 px bez JS grešaka; 96 kombinacija Ramova se izvozi bez izuzetka; delovi staju na ploču; putanje izvoza su bezbedne.

Nije provereno: Creality Print i štampa, Windows prozor. Skripte i snimci pregleda su ostali u oblaku (nisu u repou).
