# SAN – závěrečný projekt, tým I

**Autoři:** Zinaida Parashchuk, Lenka Čelakovská, Veronika Tvrdíková, Ian Kleinbauer

**Výzkumná otázka:** Jaký je vliv aktivity na sociálních sítích na poměr lidí s psychickými
problémy v evropských zemích a v ČR, pokud jako vedlejší proměnnou zohledníme počasí?

Závislá proměnná je spotřeba antidepresiv (OECD, DDD / 1000 obyvatel / den, logaritmovaná),
hlavní vysvětlující proměnná je podíl lidí aktivních na sociálních sítích (Eurostat).
Analytický vzorek části 1: EU27 + EFTA, 2017–2024, 183 řádků, 24 zemí.
Rozšířený panel (část 1b): 2011–2024, 318 řádků, 24 zemí, další zdroje
(sebevraždy, sluneční svit, COVID stringency, nezaměstnanost mladých, setkávání s přáteli).
Podrobnosti v [`data/POSTUP_rozsireni_dat.md`](data/POSTUP_rozsireni_dat.md).

## Struktura

```
plan.pdf                          pracovní plán (15. 11. 2026)
poznamky_vyucujiciho_team_I.pdf   zpětná vazba vyučujícího k plánu (18. 11. 2026)
data/
  01_priprava_dat.ipynb           část 1 – načtení, spojení, EDA, outliery, předpoklady (2017–2024)
  01_priprava_dat_2011_2024.ipynb stejné kontroly na rozšířeném panelu 2011–2024 (má nahradit
                                  01_priprava_dat.ipynb po kontrole Veronikou)
  02_stazeni_dat.py               část 1b – stažení všech zdrojů přes API, panel země × rok (2011–2024)
  03_panel.py                     část 1b – odvozené proměnné, metodické zlomy, analytický vzorek,
                                  kontrola proti části 1
  src/                            stahování a čtení zdrojů (config, utils, loaders)
  SOURCES.md                      zdroje dat části 1
  POSTUP_rozsireni_dat.md         popis části 1b: zdroje, vzorek, zlomy, kontrola kvality
  Shrnutí_část1_Veronika.docx     shrnutí a doporučení z části 1
  raw/                            data části 1 (ručně se neupravují); raw/api_cache/ = cache
                                  skriptu 02 (není v gitu)
  processed/                      část 1: dataset_2017_2024.csv, analysis_ready.csv
                                  část 1b: panel_rozsireny.csv, analysis_rozsireny.csv, jednotlivé zdroje
  kontrola/                       pokrytí, zlomy v řadách, kontrola proti části 1,
                                  příznaky odlehlých hodnot 2011–2024
tests/test_offline.py             test stahovací pipeline na simulovaných datech (bez internetu)
models/
  02_regrese.ipynb                část 2 – OLS, fixní efekty, výběr proměnných, CV
  03_smisene_modely.ipynb         část 3 – smíšené modely (náhodná úroveň a sklon)
  04_pca_shlukovani.ipynb         část 4 – PCA počasí, shlukování zemí
```

## Spuštění

```
pip install -r requirements.txt
```

Notebooky se spouští ze své složky. `data/01_priprava_dat.ipynb` vytvoří soubory
v `data/processed/`, ze kterých čtou notebooky ve složce `models/` (každý samostatně).

Rozšířený panel (skripty se spouští z kořene repa):

```
python data/02_stazeni_dat.py    # stáhne zdroje (cache v data/raw/api_cache) a spojí je
python data/03_panel.py          # analytický panel + kontrola proti části 1
python tests/test_offline.py     # test pipeline bez internetu
```
