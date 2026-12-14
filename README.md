# SAN – závěrečný projekt, tým I

**Autoři:** Zinaida Parashchuk, Lenka Čelakovská, Veronika Tvrdíková, Ian Kleinbauer

**Výzkumná otázka:** Jaký je vliv aktivity na sociálních sítích na poměr lidí s psychickými
problémy v evropských zemích a v ČR, pokud jako vedlejší proměnnou zohledníme počasí?

Závislá proměnná je spotřeba antidepresiv (OECD, DDD / 1000 obyvatel / den, logaritmovaná),
hlavní vysvětlující proměnná je podíl lidí aktivních na sociálních sítích (Eurostat).
Analytický vzorek: EU27 + EFTA, 2017–2024, 183 řádků, 24 zemí.

## Struktura

```
plan.pdf                          pracovní plán (15. 11. 2026)
poznamky_vyucujiciho_team_I.pdf   zpětná vazba vyučujícího k plánu (18. 11. 2026)
reserse.md                        rešerše a srovnání výsledků s existujícími studiemi
report/                           finální report (SAN_tym_I_report.pdf / .docx, sestaví build_report.py)
prezentace/                       prezentace (SAN_tym_I_prezentace.pptx / .pdf, sestaví build_prezentace.py)
data/
  01_priprava_dat.ipynb           část 1 – načtení, spojení, EDA, outliery, předpoklady
  01b_doplnkova_data.ipynb        část 1b – COVID Stringency Index, setkávání s přáteli (otázka e)
  SOURCES.md                      zdroje dat a nastavení stažení
  Shrnutí_část1_Veronika.docx     shrnutí a doporučení z části 1
  raw/                            stažená data (ručně se neupravují)
  processed/                      dataset_2017_2024.csv, analysis_ready.csv,
                                  analysis_ready_stringency.csv, friends_2015_2022.csv
models/
  02_regrese.ipynb                část 2 – OLS, fixní efekty, výběr proměnných, CV
  02_regrese_doplneno.ipynb       část 2 doplněná (kopie 02_regrese + stringency, Ridge, otázka e) – k revizi, nahradí 02_regrese
  03_smisene_modely.ipynb         část 3 – smíšené modely (náhodná úroveň a sklon)
  03_smisene_modely_doplneno.ipynb  část 3 doplněná (kopie 03 + stringency v ME3, GEE AR(1)) – k revizi, nahradí 03_smisene_modely
  04_pca_shlukovani.ipynb         část 4 – PCA počasí, shlukování zemí
```

## Spuštění

```
pip install -r requirements.txt
```

Notebooky se spouští ze své složky. `data/01_priprava_dat.ipynb` a `data/01b_doplnkova_data.ipynb`
vytvoří soubory v `data/processed/`, ze kterých čtou notebooky ve složce `models/` (každý samostatně).

Pořadí spuštění:

1. `data/01_priprava_dat.ipynb` – spojení dat, EDA → `analysis_ready.csv`
2. `data/01b_doplnkova_data.ipynb` – Stringency Index, setkávání s přáteli
3. `models/02_regrese_doplneno.ipynb` – regrese (část 2)
4. `models/03_smisene_modely_doplneno.ipynb` – smíšené modely (část 3)
5. `models/04_pca_shlukovani.ipynb` – PCA a shlukování (část 4)
6. `report/build_report.py` – report (obrázky a čísla z výstupů notebooků; PDF přes LibreOffice)
7. `prezentace/build_prezentace.py` – prezentace (obrázky z `report/obrazky`)
