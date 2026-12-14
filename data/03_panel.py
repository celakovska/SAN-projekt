"""03 – Sestavení analytického panelu (rozšířený dataset 2011–2024).

Spojení zdrojů, odvozené proměnné, kontrola kvality.
Vstupy:  data/processed/panel.csv (výstup 02_stazeni_dat.py),
         data/processed/analysis_ready.csv (část 1, kontrola)
Výstupy: data/processed/panel_rozsireny.csv     – všechny země × roky, odvozené proměnné
         data/processed/analysis_rozsireny.csv  – analytický vzorek (Y i X vyplněné)
         data/kontrola/*.csv                    – pokrytí, zlomy v řadách, kontrola proti části 1

Odvozené proměnné odpovídají části 1 (01_priprava_dat.ipynb), aby šly výsledky srovnat:
log_antidep, log_gdp, period (pre / covid / post), method_social, method_psych.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent
sys.path.insert(0, str(DATA))
from src.config import ISO2_TO_ISO3, PROCESSED_DIR  # noqa: E402

OUT = DATA / "kontrola"
OUT.mkdir(parents=True, exist_ok=True)
CAST1 = PROCESSED_DIR / "analysis_ready.csv"

JUMP_Z = 4.0  # hranice robustního z-skóre pro meziroční skok (stejně jako v části 1)
BREAK_MIN_CHANGE = 5.0  # zlom (příznak b) se počítá jen při meziroční změně >= 5 %
# Ruční rozhodnutí z části 1: skok bez příznaku b považovaný za změnu metodiky
MANUAL_BREAKS = {"social_all_raw": [("DEU", 2024)]}


def robust_z(s: pd.Series) -> pd.Series:
    med = s.median()
    mad = (s - med).abs().median() * 1.4826
    return (s - med) / mad if mad > 0 else s * np.nan


def jumps(df: pd.DataFrame, col: str) -> pd.Series:
    """Meziroční % změna, robustní z-skóre v rámci roku, |z| > JUMP_Z."""
    ch = df.groupby("iso3")[col].pct_change(fill_method=None) * 100
    z = ch.groupby(df["year"]).transform(robust_z)
    return z.abs() > JUMP_Z


def method_counter(df: pd.DataFrame, var: str, flag_col: str) -> pd.Series:
    """Počet změn metodiky od začátku řady do daného roku (platí i pro další roky).

    Pravidlo odpovídá rozhodnutím v části 1: zlom = příznak Eurostatu 'b'
    a zároveň meziroční změna alespoň BREAK_MIN_CHANGE % (zlomy bez viditelného
    skoku – např. psychiatři BEL 2023, DNK 2022 – data neovlivní) + ruční výjimky.
    Zlom bez předchozí hodnoty (začátek řady) se nepočítá."""
    ch = df.groupby("iso3")[var].pct_change(fill_method=None) * 100
    is_b = df[flag_col].astype(str).str.contains("b", case=False, na=False)
    brk = is_b & (ch.abs() >= BREAK_MIN_CHANGE)
    for iso, yr in MANUAL_BREAKS.get(var, []):
        brk |= (df["iso3"] == iso) & (df["year"] == yr)
    return brk.astype(int).groupby(df["iso3"]).cumsum()


def main() -> None:
    p = pd.read_csv(PROCESSED_DIR / "panel.csv")
    n0 = len(p)
    p["iso3"] = p["geo"].map(ISO2_TO_ISO3)
    assert p["iso3"].notna().all(), "neznámý kód země"
    p = p.sort_values(["iso3", "year"]).reset_index(drop=True)

    # --- hlavní proměnné (názvy jako v části 1) ---------------------------------
    p = p.rename(columns={
        "antidep_ddd": "antidep", "sm_total": "social_all_raw", "sm_total_interp": "social_all",
        "sm_16_24_interp": "social_16_24", "sm_16_29_interp": "social_16_29",
        "sm_25_34_interp": "social_25_34", "sm_total_flag": "social_flag",
        "psy_per100k": "psychiatrists", "psy_flag": "psychiatrists_flag",
        "temp_mean_c": "temp_mean", "temp_winter_c": "temp_winter",
        "temp_summer_c": "temp_summer", "precip_mm": "precip",
        "unemp_15_24_pct": "unemp_youth", "stringency_mean": "stringency",
    })
    # 2012 se v Eurostatu nesbíralo (a pár let chybí) -> lineární interpolace uvnitř řady;
    # označeno pro citlivostní analýzu
    p["social_interpolated"] = p["social_all_raw"].isna() & p["social_all"].notna()
    p["log_antidep"] = np.log(p["antidep"])
    p["log_gdp"] = np.log(p["gdp_rel"])
    p["period"] = pd.cut(p["year"], bins=[2000, 2019, 2021, 2030],
                         labels=["pre", "covid", "post"]).astype(str)
    p["year_c"] = p["year"] - 2017  # centrovaný rok (střed panelu), pro modely

    # --- metodické zlomy ---------------------------------------------------------
    p["jump_social"] = jumps(p, "social_all_raw")
    p["jump_psych"] = jumps(p, "psychiatrists")
    p["method_social"] = method_counter(p, "social_all_raw", "social_flag")
    p["method_psych"] = method_counter(p, "psychiatrists", "psychiatrists_flag")
    zl = []
    for var, flag, jump in [("social_all_raw", "social_flag", "jump_social"),
                            ("psychiatrists", "psychiatrists_flag", "jump_psych")]:
        ch = (p.groupby("iso3")[var].pct_change(fill_method=None) * 100).round(1)
        m = p[flag].astype(str).str.contains("b", na=False) | p[jump]
        zl.append(p.loc[m, ["iso3", "year", var, flag, jump]]
                  .assign(variable=var, zmena_pct=ch[m])
                  .rename(columns={var: "hodnota", flag: "flag", jump: "skok_z4"}))
    pd.concat(zl).to_csv(OUT / "zlomy_v_radach.csv", index=False)

    assert len(p) == n0, "počet řádků se změnil"
    assert not p.duplicated(["iso3", "year"]).any(), "duplicitní země × rok"
    p.to_csv(PROCESSED_DIR / "panel_rozsireny.csv", index=False)

    # --- analytický vzorek ---------------------------------------------------------
    a = p[p["antidep"].notna() & p["social_all"].notna()].copy()
    a.to_csv(PROCESSED_DIR / "analysis_rozsireny.csv", index=False)

    vynech = p[p["iso3"].isin(a["iso3"]) & ~p.index.isin(a.index)]
    print(f"Panel: {len(p)} řádků ({p['iso3'].nunique()} zemí × {p['year'].nunique()} let)")
    print(f"Analytický vzorek: {len(a)} řádků, {a['iso3'].nunique()} zemí, "
          f"{a['year'].min()}–{a['year'].max()}")
    print(f"  z toho s interpolovanými sítěmi (2012 + díry uvnitř řad): {int(a['social_interpolated'].sum())}")
    print(f"  země mimo vzorek (chybí Y): {sorted(set(p['iso3']) - set(a['iso3']))}")
    print(f"  chybějící řádky u zemí ve vzorku: {len(vynech)} -> "
          + ", ".join(f"{r.iso3} {r.year}" for r in vynech.itertuples()))
    print("  pozorování podle období:", a["period"].value_counts().sort_index().to_dict())

    pokryti = (a.groupby("year")[["antidep", "social_all", "psychiatrists", "gdp_rel",
                                  "temp_winter", "precip", "suicide_sdr_T", "unemp_youth"]]
                 .count())
    pokryti.to_csv(OUT / "pokryti_analyza.csv")
    print("\nPočet zemí s hodnotou (analytický vzorek):\n" + pokryti.T.to_string())

    # --- kontrola kvality: shoda s daty části 1 (2017–2024) ----------------------------
    if CAST1.exists():
        v = pd.read_csv(CAST1)
        m = v.merge(p, on=["iso3", "year"], suffixes=("_v", "_n"), how="left")
        rows = []
        for c in ["antidep", "social_all", "social_16_29", "psychiatrists", "gdp_rel",
                  "temp_mean", "temp_winter", "temp_summer", "precip",
                  "method_social", "method_psych"]:
            d = (m[c + "_v"] - m[c + "_n"]).abs()
            both = m[c + "_v"].notna() & m[c + "_n"].notna()
            rows.append({"promenna": c, "spolecne_radky": int(both.sum()),
                         "jen_cast1": int((m[c + "_v"].notna() & m[c + "_n"].isna()).sum()),
                         "max_abs_rozdil": round(float(d[both].max()), 4),
                         "radky_rozdil_nad_0_5": int((d[both] > 0.5).sum())})
        qc = pd.DataFrame(rows)
        qc.to_csv(OUT / "kontrola_vs_cast1.csv", index=False)
        print("\nKontrola proti části 1 (2017–2024):\n" + qc.to_string(index=False))
        # počítadla zlomů: rozšířený panel začíná 2011, takže zlomy z let 2011–2016
        # posouvají celé počítadlo. Srovnáváme proto jen zlomy uvnitř let 2017–2024
        # (změnu počítadla od roku 2017).
        for c in ["method_social", "method_psych"]:
            for suf in ("_v", "_n"):
                base = m.groupby("iso3")[c + suf].transform("first")
                m[c + suf + "_rel"] = m[c + suf] - base
            diff = m[m[c + "_v_rel"] != m[c + "_n_rel"]][["iso3", "year", c + "_v_rel", c + "_n_rel"]]
            print(f"  zlomy v {c} uvnitř 2017–2024: rozdílných řádků {len(diff)}"
                  + (f"\n{diff.to_string(index=False)}" if len(diff) else ""))


if __name__ == "__main__":
    main()
