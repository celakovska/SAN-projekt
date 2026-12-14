# Rešerše a srovnání s existujícími studiemi

Odpověď na poznámku vyučujícího: srovnání našeho finálního modelu s existujícími studiemi,
hlavně co se týče faktorů, které ovlivňují Y, a zdůvodnění novosti (dataset × metody).

Čísla z naší analýzy pocházejí z notebooků `models/02_regrese_doplneno.ipynb`,
`models/03_smisene_modely_doplneno.ipynb` a `models/04_pca_shlukovani.ipynb`
(EU27 + EFTA, 2017–2024, Y = log spotřeby antidepresiv, X = podíl lidí na sociálních sítích).

## 1. Studie

| # | Studie | Data | Metody | Hlavní výsledek | Rozdíl oproti nám |
|---|---|---|---|---|---|
| [1] | Moravec, Gavurová, Rigelsky, Miovský (2026), *Acta Psychologica* 270, 107985 – doporučeno vyučujícím | online dotazník, ČR, leden 2025, 16+ let, n = 2 867 (v hlavním SEM n = 1 758); úzkost GAD-7, deprese PHQ-9 | quasi-Poisson regrese, Kruskal-Wallis, strukturní model (SEM), HC3 robustní regrese, interakce s věkem | delší denní **čas** na sítích souvisí s vyšší úzkostí (β = 0,155, p < 0,001) i depresivními symptomy (β = 0,138, p < 0,001); **frekvence** používání ne. Slabší vztah u 65+, ale interakce s věkem není významná | jednotlivci, jeden průřez, jedna země × my: 22–24 zemí, panel 2017–2024, agregovaná data |
| [2] | d'Hombres, Kovacic, Cabeza Martínez (2026), *SSM – Mental Health* – doporučeno vyučujícím | EU Loneliness Survey 2022, EU27, 16–35 let, n ≈ 6 300 | logit a OLS s fixními efekty zemí, SE shlukované podle zemí | víc než 2 h denně na sítích: osamělost +10 p. b., nervozita +9 p. b., deprese +5 p. b.; u deprese jen u žen (+8,8 p. b.); silnější u lidí s méně než 2 blízkými přáteli | jeden rok, jednotlivci, srovnání osob uvnitř zemí × my: vývoj v čase uvnitř zemí |
| [3] | Peano a kol. (2025), *Psychiatric Quarterly* | OECD, 30 zemí, 2010–2020, spotřeba antidepresiv v DDD | víceúrovňový model s náhodnou úrovní a sklonem země | průměrný růst 1,7 DDD ročně, zrychluje se; trendy se mezi zeměmi liší | **stejná Y i podobná metoda** jako náš model ME3, ale bez sociálních sítí, počasí a covidu (viz novost) |
| [4] | Donati, Durante, Sobbrio & Zejcirovic (2025), *Journal of Health Economics* | Itálie 2001–2013, nemocniční diagnózy | přirozený experiment: dostupnost rychlého internetu podle staré telefonní sítě | internet zvýšil počet diagnóz deprese, úzkosti a dalších poruch u mladých, ne u starších | **nejsilnější protipól** našeho nulového výsledku: kauzální efekt v Evropě, ale u mladých jednotlivců a v období nástupu internetu, ne pro celé populace 2017–2024 |
| [5] | Voss, Paiva & Delerue Matos (2021), *IJERPH* | SHARE 2020, 27 zemí, lidé 65+, n = 31 819 | logistická regrese, Stringency Index (OxCGRT) za zemi | každý bod indexu zvyšuje šanci, že se člověk cítí smutnější než před pandemií, o 3 % (OR 1,03) | stejný index jako u nás; jejich efekt je krátkodobý a subjektivní, u nás se na spotřebě antidepresiv neprojevil |
| [6] | Grigorescu, Alistar & Lincaru (2025), *Systems* 13(8), 649 – odkaz vyučujícího | Eurostat, 28 zemí, ukazatele používání internetu a digitálních dovedností | vícerozměrná a prostorová analýza | rizikové používání internetu souvisí s podílem mladých NEET (mimo vzdělání i práci) | stejný typ dat (Eurostat ISOC), ale Y = NEET, ne duševní zdraví |
| [7] | Ozkok, Rosborough & Malloy (2026), *World Happiness Report 2026*, kap. 8 – odkaz vyučujícího | Gallup World Poll, globálně | regrese, role důvěry a sociálních vazeb | vztah internetu a pohody závisí na důvěře a sociálních vazbách | Y = spokojenost; my máme antidepresiva, počasí a vývoj v čase |

## 2. Srovnání výsledků: co ovlivňuje Y

| Faktor | Studie na jednotlivcích [1, 2, 4, 5] | Studie na úrovni zemí [3] | Náš výsledek |
|---|---|---|---|
| Používání sítí | malý kladný vztah k depresi a úzkosti (β ≈ 0,14–0,16 [1]; +5 až +10 p. b. při > 2 h denně [2]); rychlý internet zvýšil diagnózy u mladých v Itálii [4] | – | uvnitř zemí žádný vztah: FE3 +0,7 % na +10 p. b. (CI −3,5; +5,1), ME3 −0,6 % (CI −1,8; +0,6), GEE AR(1) −0,1 %; bootstrap po zemích potvrzuje |
| Srovnání mezi zeměmi | – | – | země s více lidmi na sítích mají vyšší spotřebu (+14 % na +10 p. b.), ale nevýznamně (CI −3,8; +35) |
| Mladí lidé | silnější vztah u mladých a u žen [2, 4] | – | sítě 16–24 let: −1,7 % (n. s.) |
| Trend v čase | – | rostoucí, odlišný mezi zeměmi [3] | průměrně +4,6 % ročně, u většiny zemí −1,2 až +10,7 %; nejrychleji rostou země s nízkou výchozí spotřebou (POL, LVA, EST) |
| COVID | přísnější opatření → vyšší subjektivní smutek starších lidí v roce 2020 [5] | – | Stringency Index ani období covidu nemají vliv (stringency p = 0,68, interakce sítě × období p = 0,81) |
| Osobní kontakt | sítě ↔ osamělost, silněji při málo přátelích [2] | – | mladí se v roce 2022 setkávají s přáteli méně (−5,8 p. b., p = 0,004), ale pokles nesouvisí s růstem sítí (p = 0,79) |

**Shrnutí:** naše výsledky nejsou v rozporu se studiemi na jednotlivcích [1, 2, 4]. Ty měří
rozdíly mezi lidmi nebo efekt u konkrétní skupiny (mladí), my změny celých populací v čase.
Malý individuální efekt se na úrovni států nemusí projevit, a pokud ano, překryje ho rozdílné
tempo růstu spotřeby v jednotlivých zemích [3].

## 3. Novost (dataset × metody)

1. **Data:** panel evropských zemí 2017–2024, který spojuje Eurostat (sociální sítě,
   setkávání s přáteli), OECD (antidepresiva), počasí, COVID Stringency Index a kontrolní
   proměnné. Studie [1, 2, 5] mají jednotlivce v jednom roce, [4] jednu zemi a období nástupu
   internetu, [3] nemá sociální sítě. [6] používá stejná data Eurostatu o internetu,
   ale bez vazby na duševní zdraví, [7] pracuje se spokojeností na globálních datech.
2. **Metody:** fixní efekty a smíšené modely s vlastním trendem každé země, rozklad efektu
   na „mezi zeměmi“ a „uvnitř zemí“, GEE s AR(1), validace na budoucích letech,
   PCA počasí a shlukování zemí.
3. **Překryv přiznáváme:**
   - otázka sítě × duševní zdraví je v literatuře častá a [2] také pracuje s evropskými
     zeměmi (fixní efekty zemí), ale na průřezových datech jednotlivců;
   - [3] používá stejnou Y (OECD antidepresiva) a víceúrovňový model s náhodnou úrovní
     a sklonem země, tedy stejný přístup jako náš ME3. Model pro Y tedy sám o sobě nový není.
     Nové je jeho spojení se sociálními sítěmi, počasím a Stringency Indexem, rozklad
     efektu mezi zeměmi a uvnitř zemí a srovnání s fixními efekty a GEE.

## 4. Seznam literatury

1. Moravec, V., Gavurová, B., Rigelsky, M., & Miovský, M. (2026). Time spent, not use frequency: Associations between social media use and anxiety and depressive symptoms across age groups in the Czech population. *Acta Psychologica*, 270, 107985. https://doi.org/10.1016/j.actpsy.2026.107985
2. d'Hombres, B., Kovacic, M., & Cabeza Martínez, B. (2026). Social media use, loneliness and emotional distress among young people in Europe. *SSM – Mental Health*, 100621. https://doi.org/10.1016/j.ssmmh.2026.100621
3. Peano, A., Calabrese, F., Pechlivanidis, K., Mimmo, R., Politano, G., Martella, M., & Gianino, M. M. (2025). International trends in antidepressant consumption: a 10-year comparative analysis (2010–2020). *Psychiatric Quarterly*. https://doi.org/10.1007/s11126-025-10122-0
4. Donati, D., Durante, R., Sobbrio, F., & Zejcirovic, D. (2025). Lost in the net? Broadband internet and youth mental health. *Journal of Health Economics*, 103, 103017. https://doi.org/10.1016/j.jhealeco.2025.103017
5. Voss, G., Paiva, A. F., & Delerue Matos, A. (2021). A study of the association between the stringency of Covid-19 government measures and depression in older adults across Europe and Israel. *International Journal of Environmental Research and Public Health*, 18(15), 8017. https://doi.org/10.3390/ijerph18158017
6. Grigorescu, A., Alistar, V., & Lincaru, C. (2025). Digital Skills, Ethics, and Integrity—The Impact of Risky Internet Use, a Multivariate and Spatial Approach to Understanding NEET Vulnerability. *Systems*, 13(8), 649. https://doi.org/10.3390/systems13080649
7. Ozkok, Z., Rosborough, J., & Malloy, B. (2026). Internet use, social media, and wellbeing: the role of trust, social connections, and emotional bonds. In *World Happiness Report 2026*, kap. 8. https://files.worldhappiness.report/WHR26_Ch08.pdf
