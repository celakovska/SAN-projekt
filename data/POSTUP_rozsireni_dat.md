# Postup – část 1b: rozšíření datasetu (2011–2024)

Navazuje na část 1 (`data/01_priprava_dat.ipynb`), která připravila data a EDA pro roky
2017–2024. Spouští se `data/02_stazeni_dat.py` (stažení zdrojů) a `data/03_panel.py`
(analytický panel). Stahovací pipeline napsala Lenka.

## Proč rozšiřovat

Část 1 ukázala, že 95 % rozptylu Y (log spotřeby antidepresiv) tvoří rozdíly mezi zeměmi
a uvnitř zemí se sociální sítě za 8 let skoro nemění. Na vztah „roste-li v zemi používání
sítí, roste i spotřeba antidepresiv“ tak bylo málo informace: korelace bez trendu
r = 0,15, 95% CI (−0,08; 0,36).

Rozšíření na roky 2011–2024 tuto informaci přidává:

| | 2017–2024 (část 1) | 2011–2024 (rozšířeno) |
|---|---|---|
| řádků s Y i X | 183 (184*) | 318 |
| zemí | 24 | 24 |
| směrodatná odchylka `social_all` uvnitř zemí | 4,60 p. b. | 9,53 p. b. |
| medián rozpětí `social_all` v zemi | 13,6 p. b. | 30,6 p. b. |
| směrodatná odchylka `log_antidep` uvnitř zemí | 0,106 | 0,161 |

\* Rozšířený panel má navíc FRA 2020, kde je hodnota sociálních sítí lineárně
interpolovaná (Eurostat ji nemá).

## Zdroje (všechny se stahují skriptem, cache `data/raw/api_cache/`)

| # | Zdroj | Proměnné | Pokrytí ve vzorku |
|---|---|---|---|
| 1 | Eurostat `isoc_ci_ac_i` (I_IUSNET) | `social_all` (16–74 let), `social_16_24`, `social_16_29`, `social_25_34`, `social_flag` | 2012 se nesbíralo → interpolace (`social_interpolated`) |
| 2 | Eurostat `hlth_cd_asdr2`, `hlth_cd_acdr2` | `suicide_sdr_T/M/F` (standardizovaná úmrtnost na 100 000), `suicide_cdr_15_19/20_24/25_29` | 2011–2023 (2024 zatím nevydáno) |
| 3 | ERA5 přes OWID (Malta: Open-Meteo, hlavní město) | `temp_mean`, `temp_winter`, `temp_summer`, `precip` | úplné |
| 4 | Open-Meteo (ERA5, bod = hlavní město) | `sun_hours_year`, `sun_hours_dark`, `sun_share_of_daylight` | úplné; jen bod, ne celé území |
| 5 | Eurostat `hlth_rs_physcat` | `psychiatrists`, `psychiatrists_flag`, `psy_per100k_interp`, `psy_per100k_mean` | chybí SVK (vše), LUX 2013–2024, HUN 2011–2016, CZE 2014–2018, AUT 2018 |
| 6 | Eurostat `nama_10_pc`, `une_rt_a` | `gdp_rel` (% EU27, PPS – jako část 1), `gdp_eur_per_cap`, `unemp_youth` (15–24 let, %) | úplné (CHE bez `gdp_rel`, CHE ale nemá Y) |
| 7 | OxCGRT | `stringency` (roční průměr; mimo 2020–2022 = 0), `covid_period` | doporučeno vyučujícím |
| 8 | OECD Health Statistics | `antidep` (DDD/1000 obyv./den, N06A), `antidep_flag` | 24 zemí; chybí BGR, CHE, CYP, IRL, MLT, ROU |
| 9 | Eurostat `isoc_ci_ifp_fu` (I_IDAY) | `daily_total`, `daily_16_24`, `daily_16_29` – denní používání internetu (%) | 2011–2024 |
| 10 | Eurostat `ilc_scp09` | `friends_2015_2022.csv` – jak často se lidé (16–24, 16–29, 16+) vídají s přáteli a rodinou | jen 2015 a 2022, mimo panel → otázka (e) |
| 11 | Eurostat `hlth_ehis_mh1e` (EHIS) | `ehis_depression.csv` – depresivní symptomy PHQ-8 (%) | jen 2014 a 2019, mimo panel |
| 12 | Eurostat `ilc_pw01` (EU-SILC) | `life_satisfaction.csv` – spokojenost se životem (0–10) | 2013, 2018, 2021–, mimo panel |

## Analytický vzorek (`data/processed/analysis_rozsireny.csv`)

- 318 řádků, 24 zemí, 2011–2024; podle období: pre (2011–2019) 204, covid (2020–2021) 48,
  post (2022–2024) 66.
- Chybí (u zemí ve vzorku) 18 řádků: FRA 2024, GRC 2011, 2012, 2016, HRV 2024,
  ISL 2022–2024, LVA 2011, POL 2011–2018, SVN 2024. Hodnoty nedoplňujeme.
- 25 řádků má interpolované sociální sítě (2012 + FRA 2020, ISL 2015–2016) → v modelech
  citlivostní analýza bez nich.
- Sebevraždy jako druhé Y: 298 řádků (rok 2024 zatím chybí).
- 11 z 24 zemí má u antidepresiv příznak OECD **D** (odlišná definice, např. jen
  hrazená spotřeba) → úrovně mezi zeměmi nejsou plně srovnatelné, proto smíšený model /
  změny uvnitř zemí.

## Metodické zlomy

Pravidlo (`data/03_panel.py`) převádí rozhodnutí z části 1 na jednoznačné kritérium:
zlom = příznak Eurostatu **b** a meziroční změna ≥ 5 %; navíc ruční zlom DEU 2024
u sociálních sítí (rozhodnutí části 1: skok bez příznaku, návrat na původní úroveň).
`method_social` / `method_psych` počítají zlomy od začátku řady.

- sociální sítě: SWE 2016, CZE 2018, LUX 2018, BEL 2021, DEU 2021, DEU 2024;
- psychiatři: AUT 2013, EST 2013, GRC 2014, NOR 2015, ISL 2016, POL 2019, HUN 2020,
  ITA 2021, PRT 2021, NOR 2022.

Tabulka všech příznaků a skoků: `data/kontrola/zlomy_v_radach.csv`.
Nevysvětlené skoky bez příznaku (DEU 2015–2016 u sítí, SVN 2020, MLT 2023–2024 –
MLT není ve vzorku) zůstávají v datech a kontrolují se v diagnostice modelů.

## Kontrola kvality

Překryv 2017–2024 s daty části 1 (`data/kontrola/kontrola_vs_cast1.csv`):
antidepresiva, sociální sítě, psychiatři, HDP, teploty a srážky se shodují
na všech 183 společných řádcích (rozdíl 0). Zlomy metodiky uvnitř let 2017–2024 se
shodují také. Rozdíl v absolutní hodnotě počítadel je jen posun daný zlomy z let 2011–2016.

## Výhody a nevýhody

Výhody:
- téměř dvojnásobek pozorování a dvojnásobná variabilita sítí uvnitř zemí;
- druhé, na předepisování nezávislé Y (sebevraždy) s jednotnou metodikou;
- proměnné doporučené vyučujícím (stringency) a data k otázce (e) (setkávání s přáteli).

Nevýhody:
- roky 2011–2016 obsahují víc metodických zlomů a 2012 je u sítí interpolovaný;
- sebevraždy jsou vzácná událost: v malých zemích (ISL, LUX, EST) kolísají náhodně;
- sluneční svit je bod v hlavním městě, ne průměr země.
