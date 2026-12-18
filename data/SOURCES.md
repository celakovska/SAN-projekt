# Zdroje dat – SAN finální projekt, tým I

Všechny soubory ve složce `raw/` jsou stažené z veřejných zdrojů a **nikdy se ručně neupravují**. Veškeré čištění a spojování probíhá v notebooku `01_priprava_dat.ipynb` (v této složce).

Datum stažení všech souborů: **26. 11. 2026**

## Soubory v `raw/`

| Soubor | Zdroj | Dataset / indikátor | Nastavení při stažení |
|---|---|---|---|
| `eurostat_social_networks_2017_2025.csv` | Eurostat | `isoc_ci_ac_i` – Individuals: internet activities; indikátor `I_IUSNET` (participating in social networks) | Unit: Percentage of individuals (`PC_IND`); Individual type: All individuals, 16–24, 16–29, 25–34, M/F 16–29 (+ 16–19); všechny země; 2017–2025; SDMX-CSV 1.0, All selected dimensions, include non-available data |
| `oecd_antidepressants_2017_2025.csv` | OECD Health Statistics | `HEALTH_PHMC@DF_KEY_INDIC` – Pharmaceutical consumption, ATC `N06A` (antidepressants) | Unit: DDD / 1000 obyvatel / den; všechny země; 2017–2025; Filtered data in tabular text (CSV) |
| `who_mental_disorders_prevalence.csv` | WHO Europe – European Health for All database | `HFA_391` – Prevalence of mental disorders (%) | všechny země a roky; export CSV (prvních 25 řádků jsou metadata) |
| `eurostat_psychiatrists_2017_2025.csv` | Eurostat | `hlth_rs_physcat` – Physicians by category | Medical speciality: Psychiatrists (`PSY`); Unit: Per hundred thousand inhabitants; všechny země; 2017–2025; SDMX-CSV 1.0 |
| `eurostat_psychiatrists_footnotes.xlsx` | Eurostat | totéž jako výše | export do Excelu kvůli poznámkám pod čarou (metodika jednotlivých zemí) |
| `eurostat_gdp_pct_eu_2017_2025.csv` | Eurostat | `nama_10_pc` – GDP per capita | National accounts indicator: GDP at market prices (`B1GQ`); Unit: % of EU27 (from 2020) total per capita, based on PPS, current prices; 2017–2025; SDMX-CSV 1.0 |
| `eurostat_gdp_pps_2017_2025.csv` | Eurostat | `nama_10_pc` – GDP per capita | Unit: Current prices, PPS (EU27 from 2020) per capita. **Nepoužívá se** – viz poznámky níže |
| `owid_era5_temperature_monthly.csv` | Copernicus ERA5, zpracováno Our World in Data | Average monthly surface temperature | Download → Full data (CSV) |
| `owid_era5_precipitation_annual.csv` | Copernicus ERA5, zpracováno Our World in Data | Annual precipitation | Download → Full data (CSV) |
| `europe_countries.geojson` | Natural Earth (public domain) | Admin 0 – Countries, 1:110m | oříznuto na Evropu, slouží jen k vykreslení map |
| `oxcgrt_stringency_europe_2020_2022.csv` | Oxford COVID-19 Government Response Tracker (OxCGRT) | `OxCGRT_compact_national_v1.csv` – Stringency Index (`StringencyIndex_Average`), denní hodnoty 2020–2022 | staženo z https://github.com/OxCGRT/covid-policy-dataset (složka `data/`, 14. 12. 2026); celý soubor má 44 MB, uložen je jen výběr: řádky zemí EU27 + EFTA (`CountryCode`), sloupce `CountryName, CountryCode, Date, StringencyIndex_Average`, hodnoty beze změny |
| `eurostat_friends_2015_2022.csv` | Eurostat (EU-SILC) | `ilc_scp09` – Frequency of getting together with family and relatives or friends | Sex: Total; ISCED: Total; Age: 16–24, 16–29, 16+; Unit: % osob; roky 2015 a 2022 (jiné roky nejsou); staženo přes Eurostat API a převedeno do tabulky země × rok (sloupce `<frekvence>_<frd/fam_rel>_<věk>`) |
| `eurostat_social_networks_2015.csv` | Eurostat | `isoc_ci_ac_i`, `I_IUSNET` – stejný ukazatel jako `eurostat_social_networks_2017_2025.csv` | rok 2015 (pro srovnání změn s daty o setkávání s přáteli); All individuals, 16–24, 16–29; % jednotlivců; staženo přes Eurostat API (hodnoty za 2017–2024 se s daty části 1 shodují) |

## Odkazy

- Eurostat – sociální sítě: https://ec.europa.eu/eurostat/databrowser/view/isoc_ci_ac_i/default/table?lang=en
- Eurostat – psychiatři: https://ec.europa.eu/eurostat/databrowser/view/hlth_rs_physcat/default/table?lang=en
- Eurostat – HDP: https://ec.europa.eu/eurostat/databrowser/view/nama_10_pc/default/table?lang=en
- OECD – spotřeba léčiv: https://data-explorer.oecd.org/vis?df[ds]=DisseminateFinalDMZ&df[id]=HEALTH_PHMC%40DF_KEY_INDIC&df[ag]=OECD.ELS.HD&dq=..DDD_10P3HB..N06A&to[TIME_PERIOD]=false&vw=tb
- WHO – prevalence mentálních poruch: https://gateway.euro.who.int/en/indicators/hfa_391-2410-prevalence-of-mental-disorders/
- OWID – teplota: https://ourworldindata.org/grapher/average-monthly-surface-temperature
- OWID – srážky: https://ourworldindata.org/grapher/average-precipitation-per-year
- Natural Earth: https://www.naturalearthdata.com

## Poznámky ke změnám oproti plánu

- **HDP:** původně staženo v běžných cenách (PPS na obyvatele). Tato jednotka obsahuje inflaci a společný růst v čase, takže v analýze zastupovala spíš čas než ekonomickou úroveň. Proto používáme **HDP jako % průměru EU27**.
- **Počasí:** místo přímého stažení z Copernicus CDS (mřížková data, nutná vlastní agregace přes území států) jsou použita data ERA5 již zprůměrovaná po státech od Our World in Data.
- **Sluneční svit** z plánu není použit – není dostupný jako hotová agregace po státech.
- **Období:** staženo 2017–2025, analyzováno **2017–2024** (rok 2025 má neúplná a předběžná data).

## Soubory v `processed/` (vytváří notebooky)

| Soubor | Obsah |
|---|---|
| `dataset_2017_2024.csv` | všechny zdroje spojené do tabulky země × rok; všechny evropské země, 2017–2024 (320 řádků), včetně příznaků odlehlých hodnot a zlomů |
| `analysis_ready.csv` | analytický vzorek pro modely: EU27 + EFTA, 2017–2024, řádky s vyplněným Y (antidepresiva) i X (sociální sítě) – 183 řádků, 24 zemí, 27 sloupců |
| `analysis_ready_stringency.csv` | totéž + `stringency` (roční průměr Stringency Indexu, mimo 2020–2022 = 0); vytváří `01_priprava_dat.ipynb`, sekce 8 |
| `friends_2015_2022.csv` | setkávání s přáteli (% lidí, kteří se s přáteli vídají aspoň týdně: 16–24, 16–29, 16+) a podíl lidí na sociálních sítích, země × roky 2015 a 2022; vytváří `01_priprava_dat.ipynb`, sekce 8 |

Popis jednotlivých proměnných je ve slovníku proměnných v sekci 7 notebooku `01_priprava_dat.ipynb`.
