"""
literature_comparison.py -- BIFROST greenhouse-gas intensity compared with the published literature.

Panel (a): this study against the only chains with the SAME boundary -- the ship-based Danish CCS
chains of Emborg et al. (2024) -- liquefaction to permanent storage, capture excluded, expressed as
GHG emissions in % of the CO2 stored (or captured, where the source reports it that way):
% of CO2 = kg CO2e per tonne / 10.
Panel (b): the CCS value-chain efficiency -- the NET-STORED share of the CO2 captured -- EXACTLY AS
PRINTED in Table 6 of the systematic review (Emborg et al., 2026), kept only where the CO2 moves by
ship and/or pipeline (transport modes read from the review's Table 5), the modes comparable with
this study's scope. Every literature value and annotation is the Table 6 entry verbatim (three
entries are printed there as fractions, marked *). The single non-Table-6 element is this study's
own orange row, added 2026-09-01, mirroring panel (a): 100 - the chain's
emissions (9.3-10.4% of the CO2 stored, Section 4.4) = 89.6-90.7%; the chain has no capture stage
and its denominator is the CO2 stored, so the row is a reference mark, not a like-for-like value.

Studies with other boundaries (liquefaction excluded, energy-only, transport leg only, pipeline
chains without liquefaction) were plotted in earlier versions, are all documented with their
sources in literature_comparison.csv, but are NOT plotted (removed 2026-08-30): the scope is
different and they add little to the comparison.

Sources of the values (all verified against the primary documents unless flagged):
  - This study: Sections 4.4 and SI Table S17 (Scopes 1+2 bottom-up; Scope 3 from the MRIO).
  - Emborg et al. (2024), J. Clean. Prod. 143506, Table 4: sum of the liquefaction, interim storage,
    vessel, pipeline and permanent storage rows, per tonne CO2 captured. The truck legs (27, 4, 2, 1
    and 0 kg/t) are EXCLUDED: they move CO2 from the emitters to the port, a stage outside this
    study's boundary, which starts at the liquefaction plants (Section 6). Plotted: 65.2, 74, 66, 53
    and 117 kg CO2e/t -> 6.5, 7.4, 6.6, 5.3, 11.7% -- see emborg2024_table4_breakdown.csv.
  - Emborg et al. (2026), Sustain. Prod. Consum. 64, 282-304: panel (b) reproduces the "Net-stored
    [%]" column of Table 6 as printed (verified page by page). Nineteen studies
    print the column; kept are the fifteen whose transport is by ship and/or pipeline per Table 5
    (NA there = process outside the study's boundary). Excluded: Facchino et al. 2022 (89-97%
    printed; no transport in the boundary), Stefanica et al. 2016 (0.62; capture only,
    cradle-to-gate), Burger et al. 2024 (50-70%; truck-dominated, 4,304 km truck legs), Mio et al.
    2023 (90-95%; transport included but the mode is not specified in Tables 5-6). Table 6 rows
    usable for a midstream (panel-a-type) comparison are triaged in emborg2026_table6_triage.csv.
    Lacy et al. (2015) verified against the paper itself (section 2.2.1.5): "construction of a new
    91.5 km CO2 pipeline in the Tuxpan-Poza Rica-Chicontepec region" -- ONSHORE Mexico, to an oil
    field for EOR; an earlier "offshore" tag here came from misreading Table 5's layout.
    Mode audit against the papers themselves (2026-08-31, against the PDFs of the papers): CONFIRMED VERBATIM
    Volkart ("Only CO2 pipelines are considered"; 200 km, sensitivity 400 km), Iribarren ("680 km
    pipeline transportation"), Troy ("A 400 km distance ... via pipeline"), Yang ("a 200 km CO2
    pipeline"), Kev ("Pipeline distance 850 km"; mass 55,168,000 kg), Lacy (above), Boakes
    ("transported via ship to Dutch North Sea storage facilities ... assumed as 470 km"). Young:
    pipeline confirmed ("pipeline to the aquifer and sequestered") but the 588 km appears ONLY in
    the review's Table 5, not in the paper. Lerche Raadal & Saur: the E3S conference paper states
    no mode; ship 700 km + offshore pipeline rests on Table 5 (chain detailed in their ref. [23],
    the NORSUS report). Not audited against the papers (PDFs not provided): Bisinella 2021/2022,
    Shu, Haran, Kim, Xie -- modes from Table 5 (Bisinella 2022's shipping verified earlier on the
    journal page).

Documented in literature_comparison.csv but NOT plotted (different boundaries; removed 2026-08-30):
  - Carbon Limits & Northern Lights (2023): verified on norlights.com -- "0.026 tCO2e ... per ton of
    CO2 stored", shipping 91% of the total. A full value-chain LCA that DOES include scope 3
    (embodied) emissions; what it excludes is liquefaction only, because the CO2 arrives "already
    liquified by the customer".
  - Bisinella et al. (2022), Waste Manage. Res. 40(1), 79-95 (Amager Bakke; distinct from Bisinella
    et al. 2021, Waste Manage. 128): shipping 0.02 kg CO2e per tonne per km over 1,150 km = 2.3%,
    verified on the journal page; liquefaction is booked upstream with the capture plant.
  - Element Energy (2018), Shipping CO2 - UK Cost Estimation Study (for BEIS), section 5.1.5, p. 37,
    verified: "In most cases emissions stay below 2% of the transported CO2 quantity"; the counted
    emissions are from "combustion of ship fuel and generation of the consumed electricity for
    liquefaction"; "the full life-cycle analysis (LCA) emissions of the ships have not been
    included". An upper bound (<2%). Their >8% case is a 1,000-t ship that "would not be suitable
    for a CCUS project".
  - Quest: IEAGHG 2019-04 report, Table 22, verified: "Total Transported" 0.371 Mt (2015) and
    1.11 Mt (2016); "Total Transport Emissions (incl. compression)" 0.027 and 0.077 Mt CO2e -> 7.3%
    and 6.9%; "These power-related emissions account for 99% of transportation GHGs". Shell's 2022
    Quest annual status report (open.alberta.ca), verified: 0.971 Mt injected, 0.08 Mt CO2e
    transport -> 8.2% (110,695 MWhe = 114 kWh/t; 2015-16 were 112 and 108 kWh/t, so the three years
    are consistent). Compression + 64 km pipeline only, injection NOT included. The 4.2% lower
    bound plotted earlier could not be confirmed in any primary document and was dropped.
  - Yujia et al. (2014) and Hospital-Benito et al. (2023): per-process values as tabulated in
    Table 6 of the review (pipeline + injection), verified on the review's p. 14.
  - Koornneef et al. (2008), Int. J. Greenh. Gas Control 2(4), 448-467: NOT VERIFIED -- the journal
    version is paywalled and the open repository copy (dspace.library.uu.nl, handle 1874/32886)
    blocks automated retrieval. The 0.5-1% was entered during the revision; confirm before any use.
  - IPCC (2005) was never plotted: section 4.6.2, p. 192 reports "2.5% extra CO2 emissions"
    (IEA GHG, 2004) for ship transport, but the baseline of "extra" is not stated explicitly.
    Burger et al. (2024) was likewise never plotted in panel (a): their chains are inland.

Outputs: literature_comparison.csv, emborg2026_table6_net_stored.csv and
Figure_literature_comparison.png (same folder).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).resolve().parent
PLOT_GROUPS = ["this", "ship"]          # panel (a): same-boundary chains only (decision 2026-08-30)

# group, label, low, high, note  (low == high -> single value; % of CO2 stored or captured)
DATA = [
    ("this", "This study - Scopes 1-3, all hypotheses (MRIO)",                    9.3, 10.4, "headline; per t stored"),
    ("this", "This study - ship-based Phase 1 alone",                            12.0, 13.0, "2021 Danish grid"),
    ("this", "This study - Scopes 1 and 2 only",                                  2.3,  2.8, "fuel and electricity"),
    ("ship", "Emborg et al. 2024 - 18 Mtpa, Southeast Asia",                     11.7, 11.7, "70+23+12+10+2 = 117 kg/t; no truck leg"),
    ("ship", "Emborg et al. 2024 - 0.3 Mtpa, ship (DK)",                          6.5,  6.5, "19+3+43+0.2 = 65.2 kg/t; truck leg (27) excluded"),
    ("ship", "Emborg et al. 2024 - 1.5 Mtpa, ship (DK)",                          7.4,  7.4, "38+6+27+1+2 = 74 kg/t; truck leg (4) excluded"),
    ("ship", "Emborg et al. 2024 - 3.5 Mtpa, ship (DK-SE)",                       6.6,  6.6, "22+6+33+1+4 = 66 kg/t; truck leg (2) excluded"),
    ("ship", "Emborg et al. 2024 - 10 Mtpa, ship + offshore pipeline",            5.3,  5.3, "20+6+18+7+2 = 53 kg/t; truck leg (1) excluded"),
    # ---- documented but NOT plotted (different boundaries; removed 2026-08-30) ----
    ("shipx", "Carbon Limits & Northern Lights 2023 - LCA incl. Scope 3; liq. by customer", 2.6, 2.6,
     "full value-chain LCA incl. scope 3; CO2 arrives 'already liquified by the customer'; 91% ship fuel"),
    ("shipx", "Bisinella et al. 2022 - shipping 1,150 km only",                   2.3,  2.3,
     "WM&R 40(1): '0.02 kg CO2-eq per metric tonne transported per km' x 1,150 km = 23 kg/t; liquefaction booked upstream with capture"),
    ("shipx", "Element Energy 2018 - ship fuel + liquefaction electricity",       float("nan"), 2.0,
     "'In most cases emissions stay below 2% of the transported CO2 quantity' (upper bound; ships' own LCA excluded)"),
    ("pipe", "Quest 2015-2022 - compression + 64 km pipeline (operator-reported)", 6.9,  8.2,
     "0.027/0.371 (7.3%), 0.077/1.11 (6.9%) IEAGHG Table 22; 0.08/0.971 (8.2%) 2022 report"),
    ("pipe", "Yujia et al. 2014 - pipeline + injection, 50 km",                   0.9,  1.0, "review Table 6: (1.8-2.1)+(7.1-8.2) kg/t"),
    ("pipe", "Hospital-Benito et al. 2023 - pipeline + injection (H2 plant)",      0.6,  0.6, "review Table 6: 0.002+0.004+0.0001 kg/kg"),
    ("pipe", "Koornneef et al. 2008 - 50 km pipeline + injection",                0.5,  1.0,
     "NOT VERIFIED against the primary source (paywalled); confirm or remove"),
]
GROUP_NAME = {"this": "This study (BIFROST, MRIO)",
              "ship": "Ship-based chains, LCA totals incl. liquefaction, truck legs excluded",
              "shipx": "Ship-based chains, partial boundaries (NOT plotted)",
              "pipe": "Pipeline chains (NOT plotted)"}
COLOR = {"this": "#eb6834", "ship": "#2a78d6", "shipx": "#2a78d6", "pipe": "#1baf7a"}
FILLED = {"this": True, "ship": True, "shipx": False, "pipe": True}


# Panel (b): the "Net-stored [%]" column of Table 6, Emborg et al. (2026), AS PRINTED.
# "printed" is the exact Table 6 entry (three studies print a fraction -> marked * in the figure);
# lo/hi are the same values in percent, used only to place the markers. "mode" is the CO2 transport
# mode read from the review's Table 5 (NA = outside the boundary); plot = False where the transport
# is not by ship and/or pipeline (decision 2026-08-30).
DATA_FULL = [  # study, net lo %, net hi %, printed in Table 6, mode (Table 5), short mode, plotted, exclusion reason
    ("Bisinella et al. 2021 - waste-to-energy",           94, 98, "94-98%", "ship, 1,000 km",             "ship",      True,  ""),
    ("Bisinella et al. 2022 - waste-to-energy",           95, 95, "0.95",   "ship, 1,150 km",             "ship",      True,  ""),
    ("Facchino et al. 2022 - NGCC power",                 89, 97, "89-97%", "none in boundary",           "",          False, "transport not within the system boundary"),
    ("Lerche Raadal & Saur 2022 - steam production",      87, 97, "87-97%", "ship 700 km + offsh. pipe (per review Table 5; paper defers to its ref. 23)", "ship+pipe", True,  ""),
    ("Mio et al. 2023 - steel",                           90, 95, "90-95%", "not specified",              "",          False, "transport included but mode not specified in Tables 5-6"),
    ("Shu et al. 2023 - cement, steel, NGCC",             88, 95, "88-95%", "pipelines, 1,000 km",        "pipeline",  True,  ""),
    ("Boakes et al. 2023 - waste incineration",           90, 90, "0.9",    "ship, 470 km",               "ship",      True,  ""),
    ("Haran et al. 2023 - coal power",                    79, 83, "79-83%", "pipeline, 200 km",           "pipeline",  True,  ""),
    ("Troy et al. 2016 - coal power",                     74, 77, "74-77%", "pipeline, 400 km",           "pipeline",  True,  ""),
    ("Young et al. 2019 - various processes",             62, 82, "62-82%", "pipeline (588 km only in review Table 5)", "pipeline",  True,  ""),
    ("Yang et al. 2019 - coal power",                     62, 77, "62-77%", "pipeline, 200 km",           "pipeline",  True,  ""),
    ("Kim et al. 2019 - coal power",                      64, 64, "0.64",   "pipeline, 100 km",           "pipeline",  True,  ""),
    ("Stefanica et al. 2016 - lignite power",             62, 62, "0.62",   "none (capture only)",        "",          False, "cradle-to-gate, capture only"),
    ("Iribarren et al. 2013 - coal power",                56, 73, "56-73%", "pipeline, 680 km",           "pipeline",  True,  ""),
    ("Burger et al. 2024 - various processes",            50, 70, "50-70%", "truck 4,304 km + ship/pipe", "",          False, "truck-dominated inland chains"),
    ("Volkart et al. 2013 - power and cement",            39, 92, "39-92%", "pipeline, 200-400 km",       "pipeline",  True,  ""),
    ("Xie et al. 2023 - coal-to-liquid",                  28, 57, "28-57%", "pipeline",                   "pipeline",  True,  ""),
    ("Kev et al. 2023 - coal power",                      27, 36, "27-36%", "pipeline, 850 km",           "pipeline",  True,  ""),
    ("Lacy et al. 2015 - NGCC power",                     21, 36, "21-36%", "onshore pipeline, 91.5 km (EOR)", "pipeline",  True,  ""),
]
full = pd.DataFrame(DATA_FULL, columns=["study", "net stored low (%)", "net stored high (%)",
                                        "as printed in Table 6", "transport mode (review Table 5)",
                                        "mode short", "plotted in panel (b)", "exclusion reason"])
full.drop(columns=["mode short"]).to_csv(OUT / "emborg2026_table6_net_stored.csv", index=False)

table = pd.DataFrame(DATA, columns=["group", "study", "low (% of CO2)", "high (% of CO2)", "note"])
table.insert(2, "plotted in panel (a)", table["group"].isin(PLOT_GROUPS))
table.to_csv(OUT / "literature_comparison.csv", index=False)

# ---- figure: (a) same-boundary chains, (b) net-stored as printed in the review ------------------
fig, (ax, axb) = plt.subplots(1, 2, figsize=(16.5, 7.0), gridspec_kw={"width_ratios": [1.0, 1.05], "wspace": 0.98})
ax.set_title("(a) Transport-and-storage chains incl. liquefaction, capture excluded\n(same boundary as this study)",
             loc="left", fontsize=10, color="#0b0b0b")
y = 0
yticks, ylabels, group_of_row = [], [], []
for g in PLOT_GROUPS:
    y -= 0.6                                                     # gap before the group header
    ax.text(-0.3, y, GROUP_NAME[g], fontsize=9.5, fontweight="bold", ha="left", va="center", color="#0b0b0b")
    y -= 1
    for _, r in table[table["group"] == g].iterrows():
        lo, hi = r["low (% of CO2)"], r["high (% of CO2)"]
        c = COLOR[g]
        face = c if FILLED[g] else "white"
        if pd.isna(lo):                                          # upper bound only ("below X%")
            ax.plot([0, hi], [y, y], color=c, lw=1.4, ls=(0, (2.5, 2.5)), alpha=0.7, zorder=3)
            ax.plot([hi], [y], "o", ms=7, mfc=face, mec=c, mew=1.6, zorder=4)
            text = f"<{hi:g}%"
        else:
            if hi > lo:
                ax.plot([lo, hi], [y, y], color=c, lw=5, solid_capstyle="round", alpha=0.85, zorder=3)
            ax.plot([lo], [y], "o", ms=7, mfc=face, mec=c, mew=1.6, zorder=4)
            if hi > lo:
                ax.plot([hi], [y], "o", ms=7, mfc=face, mec=c, mew=1.6, zorder=4)
            text = f"{lo:g}%" if hi == lo else f"{lo:g}-{hi:g}%"
        ax.text(hi + 0.35, y, text, fontsize=8, va="center", color="#52514e")
        yticks.append(y); ylabels.append(r["study"]); group_of_row.append(g)
        y -= 1
ax.axvspan(9.3, 10.4, color="#eb6834", alpha=0.10, zorder=0)      # the headline range of this study
ax.text(9.85, y + 0.35, "this study, Scopes 1-3", fontsize=8, ha="center", va="bottom", color="#eb6834",
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.5))
ax.set_yticks(yticks)
ax.set_yticklabels(ylabels, fontsize=8.5)
for label, g in zip(ax.get_yticklabels(), group_of_row):
    if g == "this":
        label.set_fontweight("bold")
ax.set_xlim(0, 16)
ax.set_ylim(y - 0.2, 0)
ax.set_xlabel("GHG emissions of the CO₂ transport-and-storage chain (% of the CO₂ stored or captured)", fontsize=9)
ax.grid(axis="x", alpha=0.25)
ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0)
for side in ["top", "right", "left"]:
    ax.spines[side].set_visible(False)
# panel (b): net stored, as printed; markers only place the printed values on the axis
FULL_COLOR = "#4a3aa7"
fb = full[full["plotted in panel (b)"]]
fb = fb.assign(mid=(fb["net stored low (%)"] + fb["net stored high (%)"]) / 2).sort_values("mid")
yb = 0
ybs, ylabs = [], []
# this study, mirrored from panel (a): 100 - the T&S chain emissions (9.3-10.4% of the CO2 stored,
# Section 4.4). OUR OWN number, not a Table 6 entry; the chain has no capture stage.
TS_LO, TS_HI = 100 - 10.4, 100 - 9.3
axb.axvspan(TS_LO, TS_HI, color="#eb6834", alpha=0.10, zorder=0)
axb.plot([TS_LO, TS_HI], [yb, yb], color="#eb6834", lw=5, solid_capstyle="round", alpha=0.85, zorder=3)
axb.plot([TS_LO], [yb], "o", ms=7, mfc="#eb6834", mec="#eb6834", zorder=4)
axb.plot([TS_HI], [yb], "o", ms=7, mfc="#eb6834", mec="#eb6834", zorder=4)
axb.text(TS_LO - 1.4, yb, f"{TS_LO:g}-{TS_HI:g}%", fontsize=8, va="center", ha="right", color="#52514e")
ybs.append(yb); ylabs.append("This study - net of the T&S chain (no capture stage)")
yb -= 1.6                                                     # gap before the review's studies
for _, r in fb.iterrows():
    lo, hi = r["net stored low (%)"], r["net stored high (%)"]
    star = "*" if "%" not in r["as printed in Table 6"] else ""
    if hi > lo:
        axb.plot([lo, hi], [yb, yb], color=FULL_COLOR, lw=5, solid_capstyle="round", alpha=0.8, zorder=3)
    axb.plot([lo], [yb], "o", ms=6, mfc=FULL_COLOR, mec=FULL_COLOR, zorder=4)
    if hi > lo:
        axb.plot([hi], [yb], "o", ms=6, mfc=FULL_COLOR, mec=FULL_COLOR, zorder=4)
    txt = r["as printed in Table 6"] + star
    if hi >= 85:                                                  # keep annotations inside the axis
        axb.text(lo - 1.4, yb, txt, fontsize=8, va="center", ha="right", color="#52514e")
    else:
        axb.text(hi + 1.4, yb, txt, fontsize=8, va="center", color="#52514e")
    ybs.append(yb); ylabs.append(r["study"] + "  (" + r["mode short"] + ")")
    yb -= 1
axb.set_yticks(ybs)
axb.set_yticklabels(ylabs, fontsize=8.5)
axb.get_yticklabels()[0].set_fontweight("bold")
axb.set_xlim(0, 100)
axb.set_ylim(yb + 0.2, 0.8)
axb.set_title("(b) CCS value-chain efficiency: net-stored share of the CO₂ captured\n(as printed in Table 6, Emborg et al. 2026; ship and/or pipeline transport)",
              loc="left", fontsize=10, color="#0b0b0b")
axb.set_xlabel("Net stored (% of the CO₂ captured)", fontsize=9)
axb.grid(axis="x", alpha=0.25)
axb.set_axisbelow(True)
axb.tick_params(axis="y", length=0)
for side in ["top", "right", "left"]:
    axb.spines[side].set_visible(False)
fig.text(0.985, 0.005,
         "Panel (b): values verbatim from Table 6; * = printed there as a fraction of the captured CO₂. Transport modes from Table 5. Excluded: Facchino 2022\n"
         "and Stefanica 2016 (no ship/pipeline transport in the boundary), Burger 2024 (truck-dominated), Mio 2023 (mode not specified).\n"
         "The scope of this study is different (capture and inland transport not included) and its results are only indicated for reference (9.3-10.4% of the CO₂ stored, Section 4.4).",
         fontsize=7.5, color="#52514e", ha="right", va="bottom")
fig.tight_layout(rect=(0, 0.045, 1, 1))
fig.savefig(OUT / "Figure_literature_comparison.png", dpi=300, bbox_inches="tight")
print(table.to_string(index=False))
