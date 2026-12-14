# Rešerše a srovnání s existujícími studiemi

Odpověď na poznámku vyučujícího: srovnání našeho finálního modelu s existujícími studiemi,
hlavně co se týče faktorů, které ovlivňují Y, a zdůvodnění novosti (dataset × metody).

Čísla z naší analýzy pocházejí z notebooků `models/02_regrese_doplneno.ipynb`,
`models/03_smisene_modely_doplneno.ipynb` a `models/04_pca_shlukovani.ipynb`
(EU27 + EFTA, 2017–2024, Y = log spotřeby antidepresiv, X = podíl lidí na sociálních sítích).

## 1. Studie doporučené vyučujícím

| # | Studie | Data | Metody | Hlavní výsledek | Rozdíl oproti nám |
|---|---|---|---|---|---|
| [1] | Moravec, Gavurová, Rigelsky, Miovský (2026), *Acta Psychologica* 270, 107985 | online dotazník, ČR, leden 2025, 16+ let, n = 2 867 (v hlavním SEM n = 1 758); úzkost GAD-7, deprese PHQ-9 | quasi-Poisson regrese, Kruskal-Wallis, strukturní model (SEM), HC3 robustní regrese, interakce s věkem | delší denní **čas** na sítích souvisí s vyšší úzkostí (β = 0,155, p < 0,001) i depresivními symptomy (β = 0,138, p < 0,001); **frekvence** používání ne. Slabší vztah u 65+, ale interakce s věkem není významná | jednotlivci, jeden průřez, jedna země × my: 22–24 zemí, panel 2017–2024, agregovaná data |
| [2] | d'Hombres, Kovacic, Cabeza Martínez (2026), *SSM – Mental Health* | EU Loneliness Survey 2022, EU27, 16–35 let, n ≈ 6 300 | logit a OLS s fixními efekty zemí, SE shlukované podle zemí | víc než 2 h denně na sítích: osamělost +10 p. b., nervozita +9 p. b., deprese +5 p. b.; u deprese jen u žen (+8,8 p. b.); silnější u lidí s méně než 2 blízkými přáteli | jeden rok, jednotlivci, srovnání osob uvnitř zemí × my: vývoj v čase uvnitř zemí |
| [3] | Grigorescu, Alistar, Lincaru (2025), *Systems* 13(8), 649 | Eurostat, 28 zemí, ukazatele používání internetu a digitálních dovedností | vícerozměrná a prostorová analýza | rizikové používání internetu souvisí s podílem mladých NEET | stejný typ dat (Eurostat ISOC), ale Y = NEET, ne duševní zdraví |
| [4] | World Happiness Report 2026, kap. 8 (Ozkok, Rosborough, Malloy) | Gallup World Poll, globálně | regrese, role důvěry a sociálních vazeb | vztah internetu a pohody závisí na důvěře a sociálních vazbách | Y = spokojenost; my máme antidepresiva a počasí |

## 2. Další relevantní práce

| # | Studie | Výsledek | Vztah k naší práci |
|---|---|---|---|
| [5] | Vuorre & Przybylski (2024), *Clinical Psychological Science* | ~200 zemí, 2000–2019: šíření internetu nemá konzistentní vztah k depresi, úzkosti ani sebepoškozování | **nejbližší naší práci** (úroveň států, čas). Náš výsledek je s ním v souladu |
| [6] | Orben & Przybylski (2019), *Nature Human Behaviour* | vztah technologií a pohody dospívajících je záporný, ale vysvětluje nejvýš 0,4 % rozptylu | malý individuální efekt nemusí být na úrovni států vidět |
| [7] | Vuorre, Orben & Przybylski (2021), *Clinical Psychological Science* | souvislost technologií a duševních problémů dospívajících v čase nesílí | podporuje náš nulový výsledek pro změny v čase |
| [8] | Twenge a kol. (2018), *Clinical Psychological Science* | nárůst depresivních symptomů souběžně s rozšířením smartphonů | protipól: časová shoda trendů. U nás kladný vztah bez trendu (+12,9 % na +10 p. b., p = 0,025) po přidání trendu zmizí |
| [9] | Braghieri, Levy & Makarin (2022), *American Economic Review* | zavedení Facebooku na univerzitách zhoršilo duševní zdraví studentů (kvazi-experiment) | kauzální design na jednotlivcích; my kauzalitu neprokazujeme |
| [10] | Allcott a kol. (2020), *American Economic Review* | 4 týdny bez Facebooku mírně zvýšily subjektivní pohodu (experiment) | krátkodobý individuální efekt × náš dlouhodobý agregovaný pohled |
| [11] | Keles, McCrae & Grealish (2020), *Int. J. of Adolescence and Youth* | používání sítí koreluje s depresí a úzkostí, ale převažují průřezové designy | shrnutí individuální evidence |
| [12] | Lewer a kol. (2015), *British Journal of Psychiatry* | užívání antidepresiv v 27 zemích EU souvisí s výdaji na zdravotnictví a postoji k duševním nemocem | vysvětluje, proč antidepresiva nejsou čistý ukazatel deprese a proč se zaměřujeme na změny uvnitř zemí |
| [13] | Martella a kol. (2024), *Health Services Insights* | OECD, 14 zemí, 2012–2021: spotřeba antidepresiv roste a trendy se mezi zeměmi liší | potvrzuje náš náhodný sklon trendu (LRT p < 0,001) |
| [14] | Taniguchi a kol. (2022), *Psychiatry International* | omezená evidence, některé studie: méně slunce → vyšší riziko deprese | počasí jako vedlejší proměnná |
| [17] | Peano a kol. (2025), *Psychiatric Quarterly* | OECD, 30 zemí, 2010–2020, spotřeba antidepresiv v DDD: víceúrovňový model s náhodnou úrovní a sklonem země; průměrný růst 1,7 DDD ročně, zrychluje se, trendy se mezi zeměmi liší | **stejná Y i podobná metoda** jako náš model ME3, ale bez sociálních sítí, počasí a covidu (viz novost) |
| [18] | Donati, Durante, Sobbrio & Zejcirovic (2025), *Journal of Health Economics* | Itálie 2001–2013, přirozený experiment (dostupnost rychlého internetu podle staré telefonní sítě): internet zvýšil počet diagnóz deprese, úzkosti a dalších poruch u mladých, ne u starších | **nejsilnější protipól** našeho nulového výsledku: kauzální efekt v Evropě, ale u mladých jednotlivců a v období nástupu internetu, ne pro celé populace 2017–2024 |
| [19] | Voss, Paiva & Delerue Matos (2021), *IJERPH* | SHARE 2020, 27 zemí, lidé 65+: každý bod Stringency Indexu (OxCGRT) zvyšuje šanci, že se člověk cítí smutnější než před pandemií, o 3 % (OR 1,03) | stejný index jako u nás; jejich efekt je krátkodobý a subjektivní, u nás se na spotřebě antidepresiv neprojevil |

Metodické zdroje: [15] Bell & Jones (2015) – rozklad efektu uvnitř a mezi skupinami;
[16] Robinson (1950) – ekologický klam.

## 3. Srovnání výsledků: co ovlivňuje Y

| Faktor | Studie na jednotlivcích [1, 2, 6, 9, 11] | Studie na úrovni zemí [5, 12, 13] | Náš výsledek |
|---|---|---|---|
| Používání sítí | malý kladný vztah k depresi a úzkosti [1, 2, 6] (β ≈ 0,14–0,16 [1]; ≤ 0,4 % rozptylu [6]); rychlý internet zvýšil diagnózy u mladých v Itálii [18] | šíření internetu bez konzistentního vztahu [5] | uvnitř zemí žádný vztah: FE3 +0,7 % na +10 p. b. (CI −3,5; +5,1), ME3 −0,6 % (CI −1,8; +0,6), GEE AR(1) −0,1 %; bootstrap po zemích potvrzuje |
| Srovnání mezi zeměmi | – | – | země s více lidmi na sítích mají vyšší spotřebu (+14 % na +10 p. b.), ale nevýznamně (CI −3,8; +35) |
| Mladí lidé | silnější vztah u mladých a u žen [2] | – | sítě 16–24 let: −1,7 % (n. s.) |
| Zdravotní systém, postoje | – | silný vliv na úroveň antidepresiv [12] | 95 % rozptylu Y tvoří rozdíly mezi zeměmi (ICC 0,95); shluky zemí podle sítí, HDP a počasí se ve spotřebě neliší (p = 0,27) |
| Trend v čase | – | rostoucí, odlišný mezi zeměmi [13, 17] | průměrně +4,6 % ročně, u většiny zemí −1,2 až +10,7 %; nejrychleji rostou země s nízkou výchozí spotřebou (POL, LVA, EST) |
| COVID | přísnější opatření → vyšší subjektivní smutek starších lidí v roce 2020 [19] | – | Stringency Index (OxCGRT) ani období covidu nemají vliv (stringency p = 0,68, interakce sítě × období p = 0,81) |
| Počasí | méně slunce → mírně vyšší riziko deprese [14] | – | žádná podoba počasí není významná; PCA sloučí počasí do 2 faktorů (92 % rozptylu) |
| Osobní kontakt | sítě ↔ osamělost, silněji při málo přátelích [2] | – | mladí se v roce 2022 setkávají s přáteli méně (−5,8 p. b., p = 0,004), ale pokles nesouvisí s růstem sítí (p = 0,79) |

**Shrnutí:** naše výsledky nejsou v rozporu s individuálními studiemi [1, 2]. Ty měří
rozdíly mezi lidmi v jednom okamžiku, my změny celých populací v čase. Malý individuální
efekt [6] ani efekt u mladých [18] se na úrovni států nemusí projevit, a pokud ano, překryje ho rozdílné tempo růstu
spotřeby v jednotlivých zemích [13] a rozdíly ve zdravotních systémech [12]. Shodujeme se
se studií na úrovni států [5].

## 4. Novost (dataset × metody)

V nalezených pracích jsme stejnou kombinaci dat a metod nenašli:

1. **Data:** panel evropských zemí 2017–2024, který spojuje Eurostat (sociální sítě,
   setkávání s přáteli), OECD (antidepresiva), počasí, COVID Stringency Index a kontrolní
   proměnné. Studie [1, 2] mají jednotlivce v jednom roce, [5] globální data
   s internetem místo sociálních sítí a bez antidepresiv, [12, 13] nemají sociální sítě.
2. **Metody:** fixní efekty a smíšené modely s vlastním trendem každé země, rozklad efektu
   na „mezi zeměmi“ a „uvnitř zemí“, GEE s AR(1), validace na budoucích letech,
   PCA počasí a shlukování zemí.
3. **Překryv přiznáváme:**
   - otázka sítě × duševní zdraví je v literatuře častá a [2] také pracuje s evropskými
     zeměmi (fixní efekty zemí), ale na průřezových datech jednotlivců;
   - [17] používá stejnou Y (OECD antidepresiva) a víceúrovňový model s náhodnou úrovní
     a sklonem země, tedy stejný přístup jako náš ME3. Model pro Y tedy sám o sobě nový není.
     Nové je jeho spojení se sociálními sítěmi, počasím a Stringency Indexem, rozklad
     efektu mezi zeměmi a uvnitř zemí a srovnání s fixními efekty a GEE.

## 5. Seznam literatury

1. Moravec, V., Gavurová, B., Rigelsky, M., & Miovský, M. (2026). Time spent, not use frequency: Associations between social media use and anxiety and depressive symptoms across age groups in the Czech population. *Acta Psychologica*, 270, 107985. https://doi.org/10.1016/j.actpsy.2026.107985
2. d'Hombres, B., Kovacic, M., & Cabeza Martínez, B. (2026). Social media use, loneliness and emotional distress among young people in Europe. *SSM – Mental Health*, 100621. https://doi.org/10.1016/j.ssmmh.2026.100621
3. Grigorescu, A., Alistar, V., & Lincaru, C. (2025). Digital Skills, Ethics, and Integrity—The Impact of Risky Internet Use, a Multivariate and Spatial Approach to Understanding NEET Vulnerability. *Systems*, 13(8), 649. https://doi.org/10.3390/systems13080649
4. Ozkok, Z., Rosborough, J., & Malloy, B. (2026). Internet use, social media, and wellbeing: the role of trust, social connections, and emotional bonds. In *World Happiness Report 2026*, kap. 8. https://files.worldhappiness.report/WHR26_Ch08.pdf
5. Vuorre, M., & Przybylski, A. K. (2024). Global well-being and mental health in the internet age. *Clinical Psychological Science*, 12(5), 917–935. https://doi.org/10.1177/21677026231207791
6. Orben, A., & Przybylski, A. K. (2019). The association between adolescent well-being and digital technology use. *Nature Human Behaviour*, 3, 173–182. https://doi.org/10.1038/s41562-018-0506-1
7. Vuorre, M., Orben, A., & Przybylski, A. K. (2021). There is no evidence that associations between adolescents' digital technology engagement and mental health problems have increased. *Clinical Psychological Science*, 9(5), 823–835. https://doi.org/10.1177/2167702621994549
8. Twenge, J. M., Joiner, T. E., Rogers, M. L., & Martin, G. N. (2018). Increases in depressive symptoms, suicide-related outcomes, and suicide rates among U.S. adolescents after 2010 and links to increased new media screen time. *Clinical Psychological Science*, 6(1), 3–17. https://doi.org/10.1177/2167702617723376
9. Braghieri, L., Levy, R., & Makarin, A. (2022). Social media and mental health. *American Economic Review*, 112(11), 3660–3693. https://doi.org/10.1257/aer.20211218
10. Allcott, H., Braghieri, L., Eichmeyer, S., & Gentzkow, M. (2020). The welfare effects of social media. *American Economic Review*, 110(3), 629–676. https://doi.org/10.1257/aer.20190658
11. Keles, B., McCrae, N., & Grealish, A. (2020). A systematic review: the influence of social media on depression, anxiety and psychological distress in adolescents. *International Journal of Adolescence and Youth*, 25(1), 79–93. https://doi.org/10.1080/02673843.2019.1590851
12. Lewer, D., O'Reilly, C., Mojtabai, R., & Evans-Lacko, S. (2015). Antidepressant use in 27 European countries: associations with sociodemographic, cultural and economic factors. *British Journal of Psychiatry*, 207(3), 221–226. https://doi.org/10.1192/bjp.bp.114.156786
13. Martella, M., Minutiello, E., & Gianino, M. M. (2024). Patterns of antidepressant and anxiolytic use and spending in 14 European countries (2012–2021): a comprehensive time series analysis. *Health Services Insights*, 17. https://doi.org/10.1177/11786329241282526
14. Taniguchi, K., Takano, M., Tobari, Y., Hayano, M., Nakajima, S., Mimura, M., Tsubota, K., & Noda, Y. (2022). Influence of external natural environment including sunshine exposure on public mental health: a systematic review. *Psychiatry International*, 3(1), 91–113. https://doi.org/10.3390/psychiatryint3010008
15. Bell, A., & Jones, K. (2015). Explaining fixed effects: random effects modeling of time-series cross-sectional and panel data. *Political Science Research and Methods*, 3(1), 133–153. https://doi.org/10.1017/psrm.2014.7
16. Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review*, 15(3), 351–357.
17. Peano, A., Calabrese, F., Pechlivanidis, K., Mimmo, R., Politano, G., Martella, M., & Gianino, M. M. (2025). International trends in antidepressant consumption: a 10-year comparative analysis (2010–2020). *Psychiatric Quarterly*. https://doi.org/10.1007/s11126-025-10122-0
18. Donati, D., Durante, R., Sobbrio, F., & Zejcirovic, D. (2025). Lost in the net? Broadband internet and youth mental health. *Journal of Health Economics*, 103, 103017. https://doi.org/10.1016/j.jhealeco.2025.103017
19. Voss, G., Paiva, A. F., & Delerue Matos, A. (2021). A study of the association between the stringency of Covid-19 government measures and depression in older adults across Europe and Israel. *International Journal of Environmental Research and Public Health*, 18(15), 8017. https://doi.org/10.3390/ijerph18158017
