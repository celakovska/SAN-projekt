"""Sestaví prezentaci (PowerPoint + PDF) z obrázků reportu.

Obrázky bere ze složky ../report/obrazky (vytváří je report/build_report.py z výstupů notebooků).
Čísla odpovídají reportu. Spuštění (ze složky prezentace/):  python build_prezentace.py
Potřebuje: python-pptx; pro PDF LibreOffice (soffice) v PATH.
"""
import shutil
import subprocess
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Cm, Pt

HERE = Path(__file__).resolve().parent
IMG = HERE.parent / "report" / "obrazky"

BLUE = RGBColor(0x1F, 0x4E, 0x79)
GREY = RGBColor(0x40, 0x40, 0x40)

prs = Presentation()
prs.slide_width, prs.slide_height = Cm(33.867), Cm(19.05)
W, H = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def textbox(slide, x, y, w, h, lines, size=18, color=GREY, bold_first=False):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        bullet = line.startswith("• ")
        p.text = line
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.space_after = Pt(8 if bullet else 4)
        if bold_first and i == 0:
            p.font.bold = True
    return tb


def slide(title, notes, bullets=None, img=None, img_left=False, text_w=None):
    s = prs.slides.add_slide(BLANK)
    bar = s.shapes.add_shape(1, 0, 0, W, Cm(0.35))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE
    bar.line.fill.background()
    t = textbox(s, Cm(1.2), Cm(0.8), W - Cm(2.4), Cm(2.6), [title], size=28, color=BLUE)
    t.text_frame.paragraphs[0].font.bold = True
    top = Cm(3.6)
    if img:
        im = Image.open(IMG / img)
        ratio = im.height / im.width
        if bullets:
            tw = text_w or Cm(12.5)
            iw = W - tw - Cm(3.4)
        else:
            iw = W - Cm(2.4)
        ih = int(iw * ratio)
        max_h = H - top - Cm(0.8)
        if ih > max_h:
            ih = max_h
            iw = int(ih / ratio)
        if bullets:
            ix = Cm(1.2) if img_left else W - iw - Cm(1.2)
            tx = (ix + iw + Cm(1.0)) if img_left else Cm(1.2)
            s.shapes.add_picture(str(IMG / img), ix, top, iw, ih)
            textbox(s, tx, top, tw, H - top - Cm(1), bullets)
        else:
            s.shapes.add_picture(str(IMG / img), int((W - iw) / 2), top, iw, ih)
    elif bullets:
        textbox(s, Cm(1.2), top, W - Cm(2.4), H - top - Cm(1), bullets, size=20)
    s.notes_slide.notes_text_frame.text = notes
    return s


# 1 titul
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(1, 0, 0, W, H)
bg.fill.solid()
bg.fill.fore_color.rgb = BLUE
bg.line.fill.background()
textbox(s, Cm(2), Cm(5), W - Cm(4), Cm(4), ["Sociální sítě, počasí a duševní zdraví v Evropě"],
        size=40, color=RGBColor(255, 255, 255)).text_frame.paragraphs[0].font.bold = True
textbox(s, Cm(2), Cm(9.2), W - Cm(4), Cm(6),
        ["Panelová analýza 24 evropských zemí, 2017–2024",
         "",
         "Tým I: Zinaida Parashchuk, Lenka Čelakovská, Veronika Tvrdíková, Ian Kleinbauer",
         "SAN – finální projekt, prosinec 2026"], size=20, color=RGBColor(255, 255, 255))
s.notes_slide.notes_text_frame.text = (
    "Představíme se a řekneme, že se ptáme, jestli sociální sítě zhoršují duševní zdraví celých evropských "
    "populací, když zohledníme počasí a vývoj v čase.")

slide("Spotřeba antidepresiv i sociální sítě v Evropě rostou současně",
      "Obě veličiny rostou téměř ve všech zemích. Spotřeba antidepresiv průměrně o 4,6 % ročně, medián podílu "
      "lidí na sítích z 59 % na 70 %. Proto se nabízí hypotéza, že sítě duševnímu zdraví škodí. Současný růst "
      "ale ještě není důkaz – roli může hrát počasí, bohatství, dostupnost péče nebo covid.",
      ["• Antidepresiva: +4,6 % ročně (průměr zemí)",
       "• Lidé na sítích: medián 59 % (2017) → 70 % (2024)",
       "• Hypotéza: sítě → méně času venku a s přáteli → horší duševní zdraví",
       "• Současný růst ≠ příčina"],
      img="obr1_vyvoj_v_case.png", text_w=Cm(11))

slide("Ptáme se: mají sítě vliv, když zohledníme počasí a čas?",
      "Hlavní otázka a sedm dílčích otázek z plánu. Pracujeme s daty za státy, takže odpovídáme na otázku "
      "o celých populacích, ne o jednotlivcích.",
      ["Jaký je vliv aktivity na sociálních sítích na poměr lidí s psychickými problémy v evropských zemích "
       "a v ČR, pokud jako vedlejší proměnnou zohledníme počasí?",
       "",
       "• (a) kvalita dat, (b) velikost vzorku, (c) jednoduchá souvislost",
       "• (d) vliv počasí a jeho sloučení do faktorů (PCA)",
       "• (e) sítě a setkávání s přáteli",
       "• (f) multikolinearita a významné prediktory",
       "• (g) skupiny podobných zemí (shlukování)",
       "",
       "Data za celé státy → závěr o populacích, ne o jednotlivcích"])

slide("Data: 24 zemí × 8 let, 95 % rozdílů tvoří rozdíly mezi zeměmi",
      "Y je spotřeba antidepresiv z OECD, protože prevalence WHO pokrývá jen 37 % dat a není srovnatelná. "
      "Hlavní X je podíl lidí na sociálních sítích z Eurostatu. Kontroly: psychiatři, HDP, změny metodiky; "
      "počasí z ERA5; Stringency Index z OxCGRT na doporučení vyučujícího. Klíčové zjištění z EDA: 95 % "
      "rozptylu tvoří rozdíly mezi zeměmi a roky jedné země nejsou nezávislé – proto modely se skupinou podle země.",
      ["• Y: spotřeba antidepresiv (OECD, DDD/1000/den, log)",
       "• X: podíl lidí na sociálních sítích (Eurostat)",
       "• Kontroly: psychiatři, HDP, změny metodiky, Stringency Index (OxCGRT)",
       "• Počasí: zimní a letní teplota, srážky (ERA5)",
       "• 183 pozorování, 24 zemí EU + EFTA (modely 164 / 22)",
       "• 94,9 % rozptylu Y = rozdíly mezi zeměmi",
       "• Korelace sítě–Y uvnitř zemí 0,66 → bez trendu 0,15",
       "• Multikolinearita teplot (VIF 73,6) → roční průměr vyřazen"])

slide("Srovnání zemí ukazuje +13 %, ale po zohlednění času efekt mizí",
      "Bez času a bez rozdílů mezi zeměmi vyjde kladný vztah +12,9 % na 10 procentních bodů. Fixní efekty "
      "zemí porovnávají zemi samu se sebou; bez trendu je efekt silný, s trendem padá k nule. Hlavní model FE3: "
      "+0,7 %, interval −3,5 až +5,1 %. Citlivostní analýzy (šedě) to potvrzují. Stepwise, LASSO i Ridge sítě "
      "nevybírají; ponechávají hlavně trend.",
      ["• Jen sítě (M1): +12,9 %, p = 0,025",
       "• Fixní efekty + trend (FE3): +0,7 % (CI −3,5; +5,1), p = 0,75",
       "• Stepwise, LASSO, Ridge: sítě nevybírají, rozhoduje trend",
       "• Citlivost: −2,2 % až +1,2 %, vždy n. s."],
      img="obr2_regrese_srovnani.png", text_w=Cm(12.5))

slide("Každá země má vlastní tempo růstu: Polsko 13 % ročně, Rakousko téměř 0",
      "Smíšený model s náhodným sklonem trendu dává každé zemi vlastní tempo růstu. LRT je vysoce významný a AIC "
      "se zlepší z −304 na −612. Země s nízkou výchozí spotřebou rostou nejrychleji (korelace −0,46) – Polsko, "
      "Lotyšsko, Estonsko dohánějí. Autokorelace reziduí, hlavní problém regrese, zmizí (0,72 → −0,10).",
      ["• Náhodný sklon trendu: LRT p < 0,001, AIC −304 → −612",
       "• Průměr +4,6 %/rok, většina zemí −1,2 až +10,7 %",
       "• Nízká výchozí spotřeba → rychlejší růst (r = −0,46)",
       "• Autokorelace reziduí 0,72 → −0,10"],
      img="obr3_tempo_rustu_zemi.png", text_w=Cm(10.5))

slide("Uvnitř zemí sítě spotřebu nemění: −0,6 % na +10 p. b.",
      "Hlavní smíšený model ME3: −0,6 %, interval −1,8 až +0,6 %. Bootstrap po zemích dává podobný interval. "
      "Rozklad ukazuje, že kladný vztah je jen mezi zeměmi (+14 %, nevýznamně), uvnitř zemí ne. GEE s AR(1) "
      "korelací, kterou vyučující doporučil pro časovou závislost, dává −0,1 %. Model bez sítí předpovídá budoucí "
      "roky dokonce o něco lépe.",
      ["• ME3: −0,6 % (CI −1,8; +0,6), LRT p = 0,34",
       "• Bootstrap po zemích: −2,1 % až +1,1 %",
       "• Mezi zeměmi +14 % (n. s.), uvnitř zemí −0,6 %",
       "• GEE AR(1): −0,1 % (CI −1,7; +1,4)",
       "• Predikce budoucích let: RMSE 0,072 (bez sítí 0,068)"],
      img="obr4_smisene_srovnani.png", text_w=Cm(12.5))

slide("Covid ani přísnost opatření růst spotřeby nevysvětlují",
      "Na doporučení vyučujícího jsme přidali Stringency Index (OxCGRT), roční průměr 0–100. Opatření byla "
      "nejpřísnější v roce 2021. Index ani v regresi, ani ve smíšeném modelu nic nevysvětluje a efekt sítí se "
      "nemění. Vliv sítí se před, během a po covidu neliší.",
      ["• Stringency Index: nejpřísnější 2021 (průměr 51,9)",
       "• FE5 (FE3 + index): p = 0,91, F-test p = 0,92",
       "• ME3 + index: LRT p = 0,67, efekt sítí stále −0,6 %",
       "• Sítě × období (před / covid / po): Wald p = 0,81",
       "• Období covidu po zohlednění trendu: žádný skok (p = 0,98)"])

slide("Počasí lze sloučit do dvou faktorů, ale spotřebu nevysvětluje",
      "PCA tří proměnných počasí: první komponenta je teplo (62 %), druhá vlhkost (30 %), dohromady 92 %. "
      "V modelu jsou dvě komponenty stejně dobré jako tři proměnné, ale nejlepší AIC má model úplně bez počasí. "
      "Počasí se v jedné zemi mezi roky mění málo.",
      ["• PC1 teplo 62 %, PC2 vlhkost 30 % → 92 %",
       "• AIC: 3 proměnné −611,8, 2 komponenty −611,3, bez počasí −615,1",
       "• Efekt sítí se nemění (−0,3 až −0,6 %)",
       "• Odpověď (d): sloučit lze, vliv nemá"],
      img="obr5_pca_pocasi.png", text_w=Cm(11))

slide("Země tvoří 4 skupiny podle geografie, ne podle sítí",
      "Shlukování podle průměrů 2017–2024. Silueta je nízká, země netvoří ostré skupiny. K-means a Ward se shodují "
      "(ARI 0,86). Skupiny: sever, severozápad, střed a jih, východ. Shluky bez spotřeby antidepresiv se ve "
      "spotřebě neliší; východ roste nejrychleji, ale jen na hranici významnosti.",
      ["• k-means = Ward (ARI 0,86), silueta 0,22–0,37",
       "• Východ: nejnižší spotřeba (33 DDD), nejrychlejší růst (6,7 %/rok)",
       "• Shluky bez Y se ve spotřebě neliší (p = 0,27)",
       "• Vliv sítí v žádné skupině (Wald p = 0,94)"],
      img="obr6_shluky.png", text_w=Cm(9.5))

slide("Mladí se s přáteli vídají méně, ale s růstem sítí to nesouvisí",
      "Data o setkávání s přáteli existují jen pro 2015 a 2022. Podíl mladých, kteří se vídají aspoň týdně, "
      "klesl o 5,8 p. b., ale nezávisle na tom, jak rostly sítě. Nevýznamné jsou všechny varianty. Omezení: dva "
      "body a pandemie mezi nimi.",
      ["• Setkávání 16–24 aspoň týdně: −5,8 p. b. (p = 0,004)",
       "• Vztah ke změně sítí: b = 0,07, p = 0,79, R² = 0,003",
       "• 16–29, celá populace, bez zlomů metodiky: vše n. s.",
       "• Omezení: jen 2015 a 2022, covid mezi nimi"],
      img="obr7_otazka_e.png", text_w=Cm(11))

slide("Studie na jednotlivcích nacházejí malý efekt, my na úrovni států žádný",
      "Studie doporučené vyučujícím pracují s jednotlivci v jednom roce a nacházejí malé kladné souvislosti. "
      "Přirozený experiment z Itálie ukazuje efekt u mladých. Peano a kol. používají stejnou Y a podobný "
      "smíšený model, ale bez sítí – to je náš překryv i rozdíl. Náš výsledek s nimi není v rozporu: měříme "
      "populace v čase, ne lidi.",
      ["• Moravec a kol. 2026 (ČR): čas na sítích ↔ úzkost β = 0,155, deprese β = 0,138",
       "• d'Hombres a kol. 2026 (EU, 16–35): > 2 h denně → deprese +5 p. b.",
       "• Donati a kol. 2025 (Itálie): rychlý internet → víc diagnóz u mladých",
       "• Voss a kol. 2021: Stringency Index → smutek starších (OR 1,03)",
       "• Peano a kol. 2025: stejná Y a model s náhodným sklonem, bez sítí",
       "",
       "Novost: panel zemí + sítě + počasí + Stringency Index, rozklad mezi / uvnitř zemí, FE vs. smíšené modely vs. GEE"])

slide("Omezení a doporučení",
      "Poctivě: antidepresiva jsou jen náhradní ukazatel, podíl lidí na sítích neměří čas, máme 8 let a 22–24 "
      "zemí, takže slabý efekt do zhruba 2 % nevyloučíme. Doporučení: na otázku vlivu sítí jsou potřeba data "
      "o jednotlivcích a čase na sítích; východ Evropy sledovat kvůli rychlému růstu spotřeby.",
      ["Omezení",
       "• Antidepresiva ≠ přímé měření duševního zdraví (11 zemí jiná definice)",
       "• Podíl lidí na sítích ≠ čas strávený na sítích",
       "• 8 let, ~23 nezávislých jednotek → efekt pod ±2 % nevyloučíme",
       "• Agregovaná data: žádné závěry o jednotlivcích ani o kauzalitě",
       "",
       "Doporučení",
       "• Pro vliv sítí použít data o jednotlivcích a čase na sítích",
       "• Sledovat rychlý růst spotřeby ve východní Evropě (dohánění léčby)"])

slide("Shrnutí: vliv sítí na spotřebu antidepresiv v Evropě jsme nenašli",
      "Hlavní sdělení: kladný vztah mezi zeměmi je dán jejich rozdíly a společným růstem. Uvnitř zemí je efekt "
      "nulový ve všech modelech. Spotřeba roste v každé zemi vlastním tempem. Počasí ani covid nic nevysvětlují. "
      "Děkujeme, otázky.",
      ["• Mezi zeměmi +13 %, uvnitř zemí ≈ 0 (FE +0,7 %, ME −0,6 %, GEE −0,1 %)",
       "• Spotřeba roste o 4,6 % ročně, každá země jiným tempem",
       "• Počasí ani Stringency Index spotřebu nevysvětlují",
       "• Mladí se vídají s přáteli méně, ale nezávisle na sítích",
       "• Výsledek doplňuje studie na jednotlivcích, není s nimi v rozporu",
       "",
       "Děkujeme za pozornost"])

out = HERE / "SAN_tym_I_prezentace.pptx"
prs.save(out)
print("uloženo:", out, "snímků:", len(prs.slides))
if shutil.which("soffice"):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(HERE), str(out)],
                   check=True, capture_output=True)
    print("PDF:", HERE / "SAN_tym_I_prezentace.pdf")
