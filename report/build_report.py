"""Sestaví finální report (Word + PDF).

Čísla v textu jsou převzatá z výstupů notebooků (data/01_priprava_dat, data/01b_doplnkova_data,
models/02_regrese_doplneno, models/03_smisene_modely_doplneno, models/04_pca_shlukovani).
Obrázky se vytahují přímo z uložených výstupů notebooků, takže po jejich přepočtu
stačí skript spustit znovu.

Spuštění (ze složky report/):  python build_report.py
Potřebuje: python-docx; pro PDF LibreOffice (soffice) v PATH.
"""
import base64
import json
import shutil
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
IMG = HERE / "obrazky"
IMG.mkdir(exist_ok=True)

# ------------------------------------------------------------------ obrázky z notebooků
# (notebook, index buňky, index výstupu) -> soubor
FIGS = {
    "obr1_vyvoj_v_case.png": ("data/01_priprava_dat.ipynb", 37, 0),
    "obr2_regrese_srovnani.png": ("models/02_regrese_doplneno.ipynb", 40, 0),
    "obr3_tempo_rustu_zemi.png": ("models/03_smisene_modely_doplneno.ipynb", 14, 0),
    "obr4_smisene_srovnani.png": ("models/03_smisene_modely_doplneno.ipynb", 40, 0),
    "obr5_pca_pocasi.png": ("models/04_pca_shlukovani.ipynb", 4, 0),
    "obr6_shluky.png": ("models/04_pca_shlukovani.ipynb", 19, 0),
    "obr7_otazka_e.png": ("models/02_regrese_doplneno.ipynb", 44, 0),
}
for name, (nb, cell, out) in FIGS.items():
    outputs = json.loads((ROOT / nb).read_text(encoding="utf-8"))["cells"][cell]["outputs"]
    pngs = [o["data"]["image/png"] for o in outputs if "image/png" in o.get("data", {})]
    (IMG / name).write_bytes(base64.b64decode(pngs[out]))

# ------------------------------------------------------------------ dokument
doc = Document()
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.3)
    s.top_margin = s.bottom_margin = Cm(2.2)


def H(text, level=1):
    doc.add_heading(text, level=level)


def P(text, bold_prefix=None):
    p = doc.add_paragraph()
    if bold_prefix:
        p.add_run(bold_prefix).bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(6)
    return p


def L(items, style="List Bullet"):
    for it in items:
        p = doc.add_paragraph(style=style)
        if isinstance(it, tuple):
            p.add_run(it[0]).bold = True
            p.add_run(it[1])
        else:
            p.add_run(it)


def T(header, rows, widths=None, caption=None):
    if caption:
        c = doc.add_paragraph()
        c.add_run(caption).italic = True
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(header):
        t.rows[0].cells[i].text = h
        for r in t.rows[0].cells[i].paragraphs[0].runs:
            r.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    for row in t.rows:
        for cell in row.cells:
            for par in cell.paragraphs:
                for r in par.runs:
                    r.font.size = Pt(9)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()


def F(name, caption, width=16):
    doc.add_picture(str(IMG / name), width=Cm(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    c = doc.add_paragraph()
    c.add_run(caption).italic = True
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER


# ================================================================== titulní strana
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("\n\n\nSociální sítě, počasí a duševní zdraví v Evropě")
r.bold = True
r.font.size = Pt(22)
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.add_run("Panelová analýza 24 evropských zemí v letech 2017–2024").font.size = Pt(14)
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.add_run("\n\nFinální projekt – Statistická analýza dat (SAN)\n"
          "Tým I: Zinaida Parashchuk, Lenka Čelakovská, Veronika Tvrdíková, Ian Kleinbauer\n"
          "prosinec 2026").font.size = Pt(12)
doc.add_page_break()

# ================================================================== abstrakt
H("Abstrakt")
P("Zkoumali jsme, zda aktivita na sociálních sítích souvisí s duševním zdravím obyvatel evropských zemí, "
  "pokud zohledníme počasí, ekonomickou úroveň a vývoj v čase. Spojili jsme veřejná data OECD (spotřeba "
  "antidepresiv), Eurostatu (podíl lidí na sociálních sítích, psychiatři, HDP, setkávání s přáteli), "
  "klimatické reanalýzy ERA5 a COVID-19 Stringency Indexu do panelu 24 zemí EU a EFTA v letech 2017–2024 "
  "(183 pozorování země × rok). Použili jsme lineární a polynomiální regresi s výběrem proměnných "
  "(stepwise, LASSO, Ridge), regresi s fixními efekty zemí, smíšené modely s vlastním trendem každé země, "
  "GEE s AR(1) korelací, analýzu hlavních komponent a shlukovou analýzu. Při prostém srovnání zemí platí, "
  "že kde je víc lidí na sítích, tam se spotřebuje víc antidepresiv (+12,9 % spotřeby na +10 procentních "
  "bodů, p = 0,025). Tento vztah ale zmizí, jakmile zohledníme, že spotřeba roste ve všech zemích v čase: "
  "hlavní model s fixními efekty dává +0,7 % (95% CI −3,5 až +5,1 %), smíšený model s vlastním trendem "
  "země −0,6 % (−1,8 až +0,6 %) a GEE s AR(1) −0,1 % (−1,7 až +1,4 %). Počasí ani přísnost covidových "
  "opatření spotřebu nevysvětlují. Mladí lidé se v roce 2022 vídali s přáteli méně než v roce 2015 "
  "(−5,8 p. b.), pokles však nesouvisí s růstem sociálních sítí. Na úrovni celých států jsme tedy vliv "
  "sociálních sítí na spotřebu antidepresiv nenašli; výsledek doplňuje studie na úrovni jednotlivců, "
  "které nacházejí malé kladné souvislosti.")
P("sociální sítě, duševní zdraví, antidepresiva, panelová data, smíšené modely, Evropa.",
  bold_prefix="Klíčová slova: ")
doc.add_page_break()

# ================================================================== 1 úvod
H("1 Úvod")
P("Duševní zdraví populace patří k nejdůležitějším tématům veřejného zdravotnictví. V Evropě dlouhodobě "
  "roste počet diagnostikovaných psychických poruch i spotřeba antidepresiv – v našich datech v průměru "
  "o 4,6 % ročně. Ve stejném období se sociální sítě staly běžnou součástí života: medián podílu lidí, "
  "kteří je používají, vzrostl v našem vzorku z 59 % v roce 2017 na 70 % v roce 2024. Často se proto říká, "
  "že za zhoršením duševního zdraví stojí právě sociální sítě – lidé podle této hypotézy tráví méně času "
  "venku a méně se osobně stýkají s přáteli.")
P("To, že dvě věci rostou současně, ale ještě neznamená, že jedna způsobuje druhou. Lidi doma drží i počasí "
  "(dlouhé tmavé zimy), roli hraje bohatství země, dostupnost psychiatrické péče nebo pandemie COVID-19. "
  "Naším cílem bylo tyto vlivy oddělit a zjistit, co zůstane.")
P("Jaký je vliv aktivity na sociálních sítích na poměr lidí s psychickými problémy v evropských zemích "
  "a v ČR, pokud jako vedlejší proměnnou zohledníme počasí?", bold_prefix="Výzkumná otázka: ")
P("Dílčí otázky:")
L(["(a) Jak vypadají dostupná data, jaké je jejich rozdělení a obsahují chybějící hodnoty nebo odlehlá pozorování?",
   "(b) Máme dostatek pozorování pro spolehlivý odhad?",
   "(c) Existuje přímá, jednoduchá souvislost mezi sítěmi a psychickými problémy?",
   "(d) Jak se vztah změní po přidání počasí? Lze korelované ukazatele počasí sloučit do menšího počtu faktorů?",
   "(e) Souvisí víc času na sítích s tím, že se lidé méně vídají s přáteli?",
   "(f) Netrpí model multikolinearitou a které prediktory jsou významné?",
   "(g) Lze najít podobné skupiny evropských zemí podle životního stylu, počasí a míry psychických problémů?"])
P("Pracujeme s daty za celé státy, ne za jednotlivce. Odpovídáme tedy na otázku, zda se rychlejší šíření "
  "sítí v zemi projevuje v duševním zdraví jejích obyvatel jako celku. To je jiná otázka než „škodí sítě "
  "konkrétnímu člověku?“ – výsledek za státy nelze automaticky přenést na jednotlivce (tzv. ekologický "
  "klam).")

# ================================================================== 2 rešerše
H("2 Rešerše a srovnání s existujícími studiemi")
P("Podrobná rešerše je v souboru reserse.md; zde shrnujeme to podstatné. Vyučující upozornil "
  "na dvě studie s podobnou otázkou:")
L([("Moravec a kol. (2026) [1]: ", "online dotazník, 2 867 obyvatel ČR ve věku 16+ (leden 2025), úzkost "
    "(GAD-7) a deprese (PHQ-9), quasi-Poisson regrese a strukturní model. Delší denní čas na sítích souvisí "
    "s vyšší úzkostí (β = 0,155) i depresivními symptomy (β = 0,138), frekvence používání ne."),
   ("d'Hombres, Kovacic a Cabeza Martínez (2026) [2]: ", "EU Loneliness Survey 2022, mladí 16–35 let ze "
    "všech 27 zemí EU, logit a OLS s fixními efekty zemí. Víc než 2 h denně na sítích souvisí s vyšší "
    "osamělostí (+10 p. b.), nervozitou (+9 p. b.) a depresí (+5 p. b., významně jen u žen).")])
P("Obě studie pracují s jednotlivci v jednom okamžiku. Přirozený experiment z Itálie (Donati a kol. "
  "2025 [4]) navíc ukázal, že rychlý internet zvýšil počet diagnóz deprese a úzkosti u mladých. Pro covid "
  "je k dispozici studie Voss a kol. (2021) [5], podle níž každý bod Stringency Indexu zvýšil šanci, že se "
  "starší lidé cítili smutnější, o 3 %. Peano a kol. (2025) [3] modelují spotřebu antidepresiv OECD ve 30 "
  "zemích a ukazují, že roste v každé zemi jiným tempem. Vyučující odkázal také na analýzu dat Eurostatu "
  "o internetu (Grigorescu a kol. 2025 [6]), která je spojuje s podílem mladých mimo školu i práci, ne "
  "s duševním zdravím, a na kapitolu World Happiness Report 2026 [7], podle níž vztah internetu a pohody "
  "závisí na důvěře a sociálních vazbách.")
P("Naše data a metody se od nalezených prací liší kombinací: panel evropských zemí 2017–2024, který spojuje "
  "sociální sítě, antidepresiva, počasí a Stringency Index, a metody, které oddělují rozdíly mezi zeměmi od "
  "změn uvnitř zemí (fixní efekty, smíšené modely s vlastním trendem země, rozklad within/between, GEE). "
  "Překryv přiznáváme: Peano a kol. (2025) [3] modelují stejnou proměnnou (spotřebu antidepresiv OECD) "
  "víceúrovňovým modelem s náhodnou úrovní a sklonem země, ale bez sociálních sítí, počasí a covidu.",
  bold_prefix="Novost. ")

# ================================================================== 3 data
H("3 Data")
H("3.1 Zdroje a spojení", 2)
T(["Proměnná", "Zdroj (dataset)", "Jednotka", "Role"],
  [["spotřeba antidepresiv", "OECD Health Statistics (ATC N06A)", "DDD / 1000 obyv. / den", "Y (logaritmovaná)"],
   ["aktivita na sociálních sítích", "Eurostat isoc_ci_ac_i (I_IUSNET)", "% osob 16–74 let", "hlavní X"],
   ["psychiatři", "Eurostat hlth_rs_physcat", "na 100 000 obyv.", "kontrola (dostupnost péče)"],
   ["HDP na obyvatele", "Eurostat nama_10_pc", "% průměru EU27 (PPS)", "kontrola (log)"],
   ["teplota zima / léto, srážky", "ERA5 (Copernicus), agregace OWID", "°C, mm/rok", "vedlejší X (počasí)"],
   ["Stringency Index", "OxCGRT (GitHub)", "0–100, roční průměr", "kontrola (covid)"],
   ["setkávání s přáteli", "Eurostat ilc_scp09 (EU-SILC 2015, 2022)", "% osob aspoň týdně", "otázka (e)"]],
  widths=[3.6, 5.2, 3.6, 3.6], caption="Tabulka 1: Použité zdroje dat (podrobnosti v data/SOURCES.md).")
P("Všechny zdroje jsme převedli na tvar 1 řádek = země × rok a sjednotili kódy zemí (ISO3). Prevalence "
  "duševních poruch od WHO pokrývá jen 37,5 % kombinací země × rok a jednotlivé země ji měří nesrovnatelně "
  "(např. Malta 0,4 %, Španělsko 12,6 %), proto jsme jako Y zvolili spotřebu antidepresiv (pokrytí 75,8 %). "
  "Ta určuje vzorek: 24 zemí EU27 + EFTA, 183 pozorování (vypadly BGR, CHE, CYP, IRL, LIE, MLT, ROU, pro "
  "které OECD data nemá). Psychiatři chybí pro LUX, SVK, CZE 2017–18 a AUT 2018, modely s touto kontrolou "
  "proto mají 164 pozorování z 22 zemí. Chybějící hodnoty jsme nedoplňovali – chybí většinou celé země.")
P("Spotřeba antidepresiv není čistý ukazatel duševního zdraví: závisí i na dostupnosti péče, úhradách "
  "a zvyklostech při předepisování a 11 z 24 zemí má u OECD příznak odlišné definice. Proto se v modelech "
  "soustředíme hlavně na změny uvnitř zemí v čase, ne na srovnání úrovní mezi zeměmi.")

H("3.2 Kontrola kvality a odlehlé hodnoty (otázka a)", 2)
L([("Rozdělení: ", "spotřeba antidepresiv (šikmost 1,06) a HDP (2,15) jsou zešikmené doprava. Po logaritmizaci "
    "je Y přibližně normální (Shapiro-Wilk p = 0,38), proto modelujeme log spotřeby."),
   ("Odlehlé úrovně: ", "robustní z-skóre (|z| > 3) označilo hlavně skutečné rozdíly mezi zeměmi – nejvyšší "
    "spotřebu má ISL a PRT, nejvyšší HDP LUX a NOR. Nejde o chyby, data ponecháváme a vliv ověřujeme citlivostní analýzou."),
   ("Skoky v čase: ", "meziroční skoky (|z| > 4) a příznaky Eurostatu odhalily změny metodiky (sítě BEL a DEU 2021, "
    "CZE a LUX 2018; psychiatři POL 2019, HUN 2020, ITA 2021, NOR 2022). Zachycují je pomocné proměnné "
    "method_social a method_psych, platné od roku zlomu."),
   ("Vícerozměrné odlehlé hodnoty: ", "PCA a Mahalanobisova vzdálenost ukazují, že Island a Norsko tvoří "
    "samostatnou skupinu (hodně lidí na sítích, vysoké HDP, chladná léta).")])
F("obr1_vyvoj_v_case.png", "Obrázek 1: Vývoj proměnných v čase. Spotřeba antidepresiv i podíl lidí na sítích "
  "rostou téměř ve všech zemích (šedě), červeně Česko, oranžově období covidu.")

H("3.3 Předpoklady a velikost vzorku (otázky b, c, f)", 2)
P("Data mají dvě vlastnosti, které určují volbu modelů:")
L([("Pozorování nejsou nezávislá: ", "94,9 % rozptylu log spotřeby tvoří rozdíly mezi zeměmi a jen 5 % změny "
    "v čase. Roky jedné země jsou si velmi podobné, proto potřebujeme modely se skupinou podle země."),
   ("Společný trend: ", "korelace sítí a spotřeby uvnitř zemí je 0,66, ale po odečtení ročního trendu jen 0,15. "
    "Velká část vztahu je dána tím, že obě veličiny rostou v čase – do modelu proto musí vstoupit čas."),
   ("Multikolinearita: ", "teploty spolu silně souvisejí; s roční průměrnou teplotou VIF až 73,6. Bez ní "
    "zůstává jen letní teplota na hranici (VIF 5,4), proto používáme zimní a letní teplotu a srážky."),
   ("Velikost vzorku: ", "bootstrap po zemích dává pro korelaci sítí a spotřeby bez trendu interval "
    "−0,08 až 0,36. 24 zemí tedy stačí k vyloučení silného vztahu, ale ne k přesnému odhadu slabého.")])

# ================================================================== 4 metody
H("4 Metody")
P("Na otázky odpovídáme čtyřmi skupinami metod, od jednoduchých k těm, které respektují strukturu dat. "
  "Efekt sítí vždy uvádíme jako procentní změnu spotřeby antidepresiv při nárůstu podílu lidí na sítích "
  "o 10 procentních bodů (Y je logaritmovaná, změna = exp(10·b) − 1).")
L([("Lineární a polynomiální regrese (OLS): ", "postupné přidávání bloků proměnných (sítě → trend → kontroly → "
    "počasí → kvadratické členy), porovnání nested F-testem, upraveným R², AIC a BIC; výběr proměnných "
    "krokovou regresí (AIC, BIC), LASSO a Ridge s křížovou validací po zemích. Směrodatné chyby jsou "
    "shlukované podle zemí (cluster SE)."),
   ("Regrese s fixními efekty zemí (FE): ", "každá země má vlastní úroveň, model tedy porovnává zemi samu se "
    "sebou v čase. Hlavní model FE3 obsahuje sítě, lineární trend, kontroly (psychiatři, log HDP, změny "
    "metodiky) a počasí."),
   ("Smíšené modely: ", "náhodná úroveň země a náhodný sklon trendu (každá země má vlastní tempo růstu), "
    "rozklad efektu sítí na složku mezi zeměmi a uvnitř zemí, likelihood-ratio testy (ML), bootstrap po "
    "zemích; jako kontrola časové závislosti GEE s AR(1) korelací."),
   ("PCA a shlukování: ", "PCA tří proměnných počasí; shlukování zemí (průměry 2017–2024) metodami k-means, "
    "Ward a Gaussian mixture (EM), volba počtu shluků podle siluety a dendrogramu."),
   ("Otázka (e): ", "regrese změny setkávání s přáteli 2015→2022 na změnu podílu lidí na sítích (22 zemí), "
    "HC3 robustní chyby a bootstrap.")])
P("Validace probíhá bez úniku informací: při křížové validaci „nová země“ se celá země drží mimo "
  "trénovací data (GroupKFold), při validaci „budoucí rok“ se model učí jen na letech před předpovídaným rokem.")

# ================================================================== 5 výsledky
H("5 Výsledky")
H("5.1 Regrese: srovnání zemí a fixní efekty (otázky c, d, f)", 2)
T(["Model", "Efekt +10 p. b. sítí", "95% CI", "p", "R² adj.", "AIC"],
  [["M1 jen sítě", "+12,9 %", "+1,5; +25,6", "0,025", "0,08", "221,1"],
   ["M2 + trend", "+12,1 %", "−0,6; +26,4", "0,063", "0,08", "222,3"],
   ["M3 + kontroly", "+3,4 %", "−10,7; +19,6", "0,657", "0,24", "194,8"],
   ["M4b + zima, léto, srážky", "+5,5 %", "−10,2; +24,0", "0,511", "0,35", "172,8"],
   ["FE0 sítě + země", "+17,6 %", "+9,9; +25,9", "< 0,001", "0,970", "−320,6"],
   ["FE1 + trend", "+1,3 %", "−3,6; +6,4", "0,610", "0,984", "−423,1"],
   ["FE3 + trend, kontroly, počasí", "+0,7 %", "−3,5; +5,1", "0,748", "0,985", "−426,1"],
   ["FE5 = FE3 + stringency", "+0,7 %", "−3,5; +5,1", "0,748", "0,985", "−424,2"]],
  widths=[4.6, 2.6, 2.8, 1.6, 1.6, 1.8],
  caption="Tabulka 2: Odhad vlivu sítí v regresních modelech (164 pozorování, 22 zemí, cluster SE).")
P("Bez zohlednění času a rozdílů mezi zeměmi vychází kladný a významný vztah (M1). Po přidání kontrolních "
  "proměnných se zmenší a interval obsahuje nulu. Kontroly i počasí model významně zlepšují (nested F-testy "
  "p < 0,001), ale tyto modely srovnávají hlavně země mezi sebou a vysvětlí jen asi třetinu rozdílů. "
  "Kvadratické členy u HDP a zimní teploty (M5) zvýší R² adj. na 0,65 a efekt sítí znovu vyjde kladný "
  "(+17 %, p = 0,03), zakřivení ale z velké části zachycuje konkrétní skupinu chladných a bohatých zemí "
  "(ISL, NOR, FIN), takže jde stále o srovnání zemí.")
P("Fixní efekty zemí jsou nezbytné (F-test p < 0,001). Bez trendu (FE0) ukazují silný kladný vztah, protože "
  "sítě i spotřeba rostou v čase. Jakmile přidáme trend, efekt klesne k nule: v hlavním modelu FE3 je "
  "+0,7 % (CI −3,5 až +5,1 %, p = 0,75). Stringency Index (FE5) výsledek nemění a sám nemá vliv "
  "(p = 0,91; nested F-test p = 0,92), stejně jako v modelu s dummy proměnnou pro období covidu (p = 0,49).")
P("Výběr proměnných vede ke stejnému závěru. Kroková regrese podle AIC i BIC vyřadí sítě, většinu počasí "
  "i Stringency Index a ponechá trend a změny metodiky (AIC navíc zimní teplotu). LASSO na datech s odečteným "
  "průměrem země ponechá prakticky jen trend; Ridge ponechá všechny proměnné, největší váhu má trend. "
  "Při validaci na budoucích letech má model FE3 chybu RMSE 0,083, model se zemí a trendem bez dalších "
  "proměnných 0,078 – další proměnné včetně sítí předpověď nezlepšují.")
P("Diagnostika FE3: rezidua nejsou normální (Shapiro-Wilk p < 0,001), mají nekonstantní rozptyl "
  "(Breusch-Pagan p < 0,001) a silnou autokorelaci uvnitř zemí (r = 0,72). Proto používáme cluster SE "
  "a v další části smíšené modely. Multikolinearita v FE3 není problém (VIF ≤ 5,1). Citlivostní analýzy "
  "(bez odlehlých hodnot, bez zemí s odlišnou definicí OECD, plný vzorek bez psychiatrů, sítě mladých 16–24 "
  "a 16–29, zpoždění o rok, vlastní trend každé země) dávají efekt mezi −2,2 % a +1,2 %, vždy nevýznamný.")
F("obr2_regrese_srovnani.png", "Obrázek 2: Efekt sítí ve všech regresních modelech. Kladný vztah je vidět jen "
  "při srovnání zemí (modře); jakmile model porovnává zemi samu se sebou a zohlední čas (zeleně), efekt je blízko nule.",
  width=13)

H("5.2 Smíšené modely a časová závislost", 2)
P("Nulový smíšený model potvrzuje, že 95 % rozptylu (ICC = 0,947) tvoří rozdíly mezi zeměmi; 164 pozorování "
  "tak nese přibližně stejnou informaci jako 23 nezávislých. S náhodnou úrovní země (ME2) vychází efekt sítí "
  "stejně jako u fixních efektů (+1,1 %, CI −2,8 až +5,2 %).")
P("Klíčové zlepšení přináší náhodný sklon trendu (ME3) – každá země má vlastní tempo růstu spotřeby. "
  "Likelihood-ratio test je vysoce významný (LR = 311,5, p < 0,001) a AIC se zlepší z −304 na −612. Průměrný "
  "růst je 4,6 % ročně, u většiny zemí mezi −1,2 a 10,7 %. Země s nízkou výchozí spotřebou rostou nejrychleji "
  "(korelace úrovně a tempa −0,46): Polsko, Lotyšsko a Estonsko, zatímco Rakousko a Maďarsko téměř vůbec. "
  "Autokorelace reziduí po přidání náhodného sklonu zmizí (0,72 → −0,10).")
F("obr3_tempo_rustu_zemi.png", "Obrázek 3: Tempo růstu spotřeby antidepresiv podle zemí (náhodný sklon modelu ME3). "
  "Země s nízkou výchozí spotřebou rostou nejrychleji; Česko roste přibližně průměrně.")
T(["Model", "Efekt +10 p. b. sítí", "95% CI", "p"],
  [["ME3 náhodná úroveň + sklon trendu (hlavní)", "−0,6 %", "−1,8; +0,6", "0,354"],
   ["ME3, bootstrap po zemích", "–", "−2,1; +1,1", "–"],
   ["uvnitř zemí (within)", "−0,6 %", "−1,9; +0,6", "0,304"],
   ["mezi zeměmi (between)", "+14,0 %", "−3,8; +35,1", "0,130"],
   ["ME3 + Stringency Index", "−0,6 %", "−1,8; +0,7", "0,380"],
   ["GEE s AR(1) korelací", "−0,1 %", "−1,7; +1,4", "0,868"]],
  widths=[7.0, 3.0, 3.0, 2.0], caption="Tabulka 3: Efekt sítí ve smíšených modelech (164 pozorování, 22 zemí).")
P("V hlavním modelu ME3 je efekt sítí −0,6 % (CI −1,8 až +0,6 %) a LRT nepotvrzuje, že by sítě model "
  "zlepšovaly (p = 0,34). Bootstrap po zemích, který nepotřebuje předpoklad normality, dává podobný interval. "
  "Rozklad efektu ukazuje, kde se skrýval kladný vztah z jednoduché regrese: mezi zeměmi je +14 % (nevýznamně, "
  "interval velmi široký), uvnitř zemí −0,6 %. Rozdíl obou složek není formálně významný (Wald p = 0,11).")
L([("Liší se vliv sítí mezi zeměmi? ", "Náhodný sklon pro sítě model nezlepšuje (LRT p = 0,78)."),
   ("Covid: ", "vliv sítí se před, během a po covidu neliší (Wald p = 0,81) a samotné období covidu "
    "po zohlednění trendu zemí nepřineslo skok ve spotřebě (p = 0,98 a 0,76). Stringency Index model "
    "nezlepšuje (LRT p = 0,67, koeficient p = 0,68)."),
   ("Časová závislost (doporučení vyučujícího): ", "GEE s AR(1) korelací odhaduje korelaci sousedních let "
    "0,99 a efekt sítí −0,1 % (CI −1,7 až +1,4 %) – závěr nezávisí na tom, zda časovou závislost řešíme "
    "náhodným sklonem, nebo korelační strukturou."),
   ("Diagnostika ME3: ", "rozptyl reziduí nezávisí na predikci (Breusch-Pagan p = 0,52), rezidua a náhodné "
    "sklony mají jen mírné odchylky od normality (Shapiro-Wilk p = 0,04 a 0,06), náhodné úrovně jsou normální (p = 0,58)."),
   ("Validace: ", "ME3 předpovídá budoucí roky nejlépe ze všech modelů (RMSE 0,072 oproti 0,083 u FE3); "
    "odebrání sociálních sítí předpověď prakticky nezmění (0,074).")])
F("obr4_smisene_srovnani.png", "Obrázek 4: Efekt sítí ve smíšených modelech. Všechny modely s časem leží blízko nuly; "
  "kladný je jen model bez času (ME0) a nepřesný odhad mezi zeměmi.", width=13)

H("5.3 PCA počasí (otázka d)", 2)
P("Tři proměnné počasí (zimní a letní teplota, srážky) jsme standardizovali a převedli na hlavní komponenty. "
  "První komponenta (62 % rozptylu) popisuje teplo – teplou zimu i léto a méně srážek; vpravo jsou jižní "
  "země, vlevo ISL, NOR a FIN. Druhá (30 %) popisuje vlhkost. Dvě komponenty tedy zachytí 92 % rozptylu.")
P("V hlavním smíšeném modelu jsou dvě komponenty stejně dobré jako tři původní proměnné (AIC −611,3 vs. "
  "−611,8) s o jeden parametr méně. Žádná podoba počasí ale není významná a nejnižší AIC (−615,1) má model "
  "úplně bez počasí. Efekt sítí se mezi variantami nemění (−0,6 %, −0,4 %, −0,3 %). Počasí se rok od roku "
  "v jedné zemi mění málo, většinu jeho rozptylu tvoří rozdíly mezi zeměmi, které zachytí úroveň země.")
F("obr5_pca_pocasi.png", "Obrázek 5: PCA počasí. Dvě komponenty (teplo a vlhkost) zachytí 92 % rozptylu; "
  "body jedné země leží blízko sebe, počasí se mezi roky mění málo.")

H("5.4 Shlukování zemí (otázka g)", 2)
P("Země jsme popsali průměry let 2017–2024 (spotřeba antidepresiv, sítě, HDP, zimní a letní teplota, srážky). "
  "Silueta je pro všechny počty shluků nízká (0,22–0,37) – evropské země netvoří ostře oddělené skupiny. "
  "Zvolili jsme k = 4 (výrazný skok v dendrogramu, interpretovatelné skupiny); k-means a Ward se shodují "
  "téměř úplně (ARI = 0,86), Gaussian mixture méně (0,56).")
T(["Shluk", "Země", "Antidepresiva [DDD]", "Růst [%/rok]", "Sítě [%]", "HDP [% EU]"],
  [["Sever", "ISL, NOR", "93,7", "3,7", "89,5", "146"],
   ["Sever a západ", "AUT, BEL, DNK, FIN, LUX, NLD, SWE", "73,3", "2,5", "70,5", "134"],
   ["Střed a jih", "CZE, DEU, ESP, FRA, GRC, HRV, ITA, PRT, SVN", "64,5", "4,1", "56,2", "88"],
   ["Východ", "EST, HUN, LTU, LVA, POL, SVK", "33,1", "6,7", "64,6", "76"]],
  widths=[2.4, 6.0, 2.4, 1.8, 1.6, 1.8], caption="Tabulka 4: Profily shluků (k-means, k = 4, průměry 2017–2024).")
P("Skupiny odpovídají spíše geografii a ekonomice než životnímu stylu. Protože spotřeba vstupovala do "
  "shlukování, ověřili jsme vztah ke spotřebě bez kruhového argumentu: shluky vytvořené jen podle sítí, HDP "
  "a počasí se ve spotřebě antidepresiv neliší (Kruskal-Wallis p = 0,27). Tempo růstu je nejvyšší ve "
  "východní skupině (6,7 % ročně), rozdíl je ale jen na hranici významnosti (p = 0,09). Vliv sítí není "
  "významný v žádné skupině a mezi skupinami se neliší (Wald p = 0,94).")
F("obr6_shluky.png", "Obrázek 6: Čtyři skupiny zemí v prostoru hlavních komponent a na mapě. Skupiny kopírují "
  "geografii: sever, severozápad, střed a jih, východ.")

H("5.5 Setkávání s přáteli (otázka e)", 2)
P("Eurostat měří, jak často se lidé vídají s přáteli, jen v letech 2015 a 2022. Porovnali jsme proto změny "
  "mezi těmito roky ve 22 zemích. Podíl mladých (16–24 let), kteří se s přáteli vídají aspoň jednou týdně, "
  "klesl v průměru o 5,8 p. b. (t-test p = 0,004), s velkými rozdíly mezi zeměmi (Estonsko −29 p. b., "
  "Polsko +10 p. b.). Podíl mladých na sítích se ve stejném období změnil jen o +0,9 p. b.")
P("Pokles setkávání s růstem sítí nesouvisí: koeficient je 0,07 p. b. na +1 p. b. sítí (CI HC3 −0,45 až "
  "+0,59, p = 0,79, R² = 0,003) a bootstrap dává stejný závěr. Nevýznamné jsou i varianty pro 16–29 let "
  "(p = 0,69), celou populaci (p = 0,42), bez zemí se změnou metodiky sítí (p = 0,63) a s kontrolou úrovně "
  "v roce 2015 (p = 0,92). Omezením jsou jen dva časové body a pandemie mezi nimi, která setkávání ovlivnila sama o sobě.")
F("obr7_otazka_e.png", "Obrázek 7: Změna podílu mladých na sítích a změna setkávání s přáteli 2015→2022. "
  "Setkávání kleslo téměř všude, ale nezávisle na tom, jak rostly sítě.", width=13)

# ================================================================== 6 diskuse
H("6 Diskuse")
H("6.1 Odpovědi na dílčí otázky", 2)
L([("(a) ", "Data pokrývají 24 zemí (183 pozorování, chybí 9 kombinací země × rok); Y je po logaritmizaci přibližně normální, odlehlé hodnoty jsou skutečné "
    "rozdíly mezi zeměmi, změny metodiky jsou ošetřené pomocnými proměnnými."),
   ("(b) ", "183 pozorování z 24 zemí stačí k vyloučení silného vztahu, ale efektivně jde o ~23 nezávislých "
    "jednotek, takže slabé vztahy nelze přesně odhadnout."),
   ("(c) ", "Jednoduchá souvislost existuje (+12,9 % na +10 p. b.), ale je dána rozdíly mezi zeměmi a společným růstem v čase."),
   ("(d) ", "Počasí vztah sítí a spotřeby nemění a samo není významné; lze ho sloučit do dvou faktorů (teplo, vlhkost) bez ztráty kvality modelu."),
   ("(e) ", "Mladí se s přáteli vídají méně, ale pokles s růstem sítí nesouvisí."),
   ("(f) ", "Multikolinearitu způsobovala roční průměrná teplota, po jejím vyřazení je VIF ≤ 5,1. Významné jsou "
    "trend a vlastní tempo růstu země; sítě, počasí ani Stringency Index významné nejsou."),
   ("(g) ", "Země tvoří čtyři volně oddělené skupiny podle geografie a ekonomiky; podle sítí, HDP a počasí se ve spotřebě antidepresiv neliší.")])
H("6.2 Odpověď na výzkumnou otázku a srovnání se studiemi", 2)
P("Na úrovni celých evropských států jsme vliv aktivity na sociálních sítích na spotřebu antidepresiv "
  "nenašli. Kladný vztah, který vidíme při prostém srovnání zemí, odráží jejich trvalé rozdíly (zdravotní "
  "systém, bohatství, způsob vykazování) a to, že sítě i spotřeba rostou v čase. Spotřeba antidepresiv roste "
  "v každé zemi vlastním tempem, které s růstem sítí nesouvisí.")
P("Výsledek není v rozporu se studiemi na jednotlivcích [1, 2, 4]: ty měří rozdíly mezi lidmi v jednom "
  "okamžiku nebo efekt u konkrétní skupiny (mladí), my změny celých populací v čase. Malý individuální efekt "
  "se na úrovni států nemusí projevit, a pokud ano, překryje ho rozdílné tempo růstu spotřeby v jednotlivých "
  "zemích, které popisuje i [3] a které jsme potvrdili náhodným sklonem. U covidu nacházíme na rozdíl od "
  "subjektivního smutku starších lidí [5] žádný vliv přísnosti opatření na spotřebu antidepresiv.")
H("6.3 Omezení", 2)
L(["Spotřeba antidepresiv je jen náhradní ukazatel duševního zdraví a její definice se mezi zeměmi liší "
   "(11 z 24 zemí); výsledky proto opíráme o změny uvnitř zemí.",
   "Podíl lidí na sítích neměří čas strávený na sítích, který je podle [1] podstatnější než samotné používání.",
   "Krátké období (8 let) a malý počet zemí; slabý efekt pod přibližně ±2 % na 10 p. b. nelze vyloučit.",
   "Agregovaná data nedovolují závěry o jednotlivcích (ekologický klam) ani o kauzalitě.",
   "Data o setkávání s přáteli jsou jen ze dvou let a pandemie mezi nimi."])

# ================================================================== 7 závěr
H("7 Závěr a doporučení")
P("Spotřeba antidepresiv v Evropě v letech 2017–2024 rostla v průměru o 4,6 % ročně, nejrychleji v zemích "
  "s nízkou výchozí spotřebou. Tento růst se nedá vysvětlit šířením sociálních sítí, počasím ani přísností "
  "covidových opatření. Pro veřejné zdravotnictví z toho plyne, že národní data o spotřebě léků nejsou "
  "vhodným nástrojem k posouzení dopadu sociálních sítí. Pro tuto otázku jsou potřeba data o jednotlivcích "
  "a o čase stráveném na sítích, ideálně opakovaná měření stejných lidí. Doporučujeme také sledovat růst "
  "spotřeby ve východoevropských zemích, kde pravděpodobně odráží dohánění dříve nedostatečné léčby.")

# ================================================================== podíl a literatura
H("Podíl členů týmu")
P("[Doplní tým.]")

H("Literatura")
refs = [
    'Moravec, V., Gavurová, B., Rigelsky, M., & Miovský, M. (2026). Time spent, not use frequency: Associations between social media use and anxiety and depressive symptoms across age groups in the Czech population. Acta Psychologica, 270, 107985. https://doi.org/10.1016/j.actpsy.2026.107985',
    "d'Hombres, B., Kovacic, M., & Cabeza Martínez, B. (2026). Social media use, loneliness and emotional distress among young people in Europe. SSM – Mental Health, 100621. https://doi.org/10.1016/j.ssmmh.2026.100621",
    'Peano, A., Calabrese, F., Pechlivanidis, K., Mimmo, R., Politano, G., Martella, M., & Gianino, M. M. (2025). International trends in antidepressant consumption: a 10-year comparative analysis (2010–2020). Psychiatric Quarterly. https://doi.org/10.1007/s11126-025-10122-0',
    'Donati, D., Durante, R., Sobbrio, F., & Zejcirovic, D. (2025). Lost in the net? Broadband internet and youth mental health. Journal of Health Economics, 103, 103017. https://doi.org/10.1016/j.jhealeco.2025.103017',
    'Voss, G., Paiva, A. F., & Delerue Matos, A. (2021). A study of the association between the stringency of Covid-19 government measures and depression in older adults across Europe and Israel. International Journal of Environmental Research and Public Health, 18(15), 8017. https://doi.org/10.3390/ijerph18158017',
    'Grigorescu, A., Alistar, V., & Lincaru, C. (2025). Digital Skills, Ethics, and Integrity—The Impact of Risky Internet Use, a Multivariate and Spatial Approach to Understanding NEET Vulnerability. Systems, 13(8), 649. https://doi.org/10.3390/systems13080649',
    'Ozkok, Z., Rosborough, J., & Malloy, B. (2026). Internet use, social media, and wellbeing: the role of trust, social connections, and emotional bonds. In World Happiness Report 2026, kap. 8.',
]
for i, ref in enumerate(refs, 1):
    p = doc.add_paragraph(f"[{i}] {ref}")
    p.paragraph_format.space_after = Pt(3)
    for r in p.runs:
        r.font.size = Pt(9.5)

H("Příloha: reprodukovatelnost")
P("Kód a data jsou v repozitáři projektu. Postup: data/01_priprava_dat.ipynb → data/01b_doplnkova_data.ipynb → "
  "models/02_regrese_doplneno.ipynb → models/03_smisene_modely_doplneno.ipynb → models/04_pca_shlukovani.ipynb; "
  "report sestaví report/build_report.py. Náhodné procesy (bootstrap, k-means) mají pevný seed.")

out = HERE / "SAN_tym_I_report.docx"
doc.save(out)
print("uloženo:", out)
if shutil.which("soffice"):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(HERE), str(out)],
                   check=True, capture_output=True)
    print("PDF:", HERE / "SAN_tym_I_report.pdf")
