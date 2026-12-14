"""
cost_share_vs_impact_share.py -- share of total expenditure versus share of each impact for groups of cost items
(electricity purchases, fuels, CAPEX, OPEX), under the classification used in the article.

Why: the model is linear in final demand, so the impacts attributable to a cost item scale one-for-one with that
item's expenditure (its industry assignment held fixed). For the project totals, a change of x % in one item moves
each impact by x % times the share of that item in THAT impact -- which equals its share of total cost only if the
item's multiplier equals the average multiplier. This script gives both shares (Section 6 and SI Table S18 of the
revised article: a 50 % CAPEX overrun, a +-20 % change in electricity prices).

Same inputs as proxy_sensitivity.py / proxy_uncertainty_by_phase.py (spend x unit footprints).
Output (same folder): cost_share_vs_impact_share.csv -- one row per hypothesis x group, with the share of total
expenditure, the share of each impact (NOS, T&S, VA, employment; world and Denmark) and the effect on each impact
of +50 % on the group (CAPEX) or +20 % on the group (electricity, all energy).
"""
from pathlib import Path
import numpy as np
import pandas as pd

CCS = Path(__file__).resolve().parents[2]                                   # ...\Documents\CCS
FD_FILE = CCS / "5. MRIOs" / "2. Input Vektor" / "Input_Vektor_USD.csv"
FD_LABEL = CCS / "4. Costs" / "2_BIFROST_Input_Vektor_Label.csv"
UNIT_DIR = CCS / "5. MRIOs" / "2. Input Vektor" / "Sensitivity_Unit"
UNIT_OUT = CCS / "5. MRIOs" / "4. Output" / "sensitivity_unit"
README = CCS / "4. Costs" / "0_GLORIA_ReadMe_057.xlsx"
OUT_DIR = Path(__file__).resolve().parent
N_ROWS = 39360
kUSD_TO_MEUR = 1 / 1.05 / 1000
ELECTRICITY_SECTOR = 93                                                     # Electric power generation, transmission and distribution

# the demand vector of the article, cell by cell
region_of_row = np.repeat(pd.read_excel(README, sheet_name="Regions")["Region_acronyms"].to_numpy(), 240)
labels = pd.read_csv(FD_LABEL, header=None).iloc[0].tolist()
Y = pd.read_csv(FD_FILE, header=None).to_numpy()
cell_list = []
for j in range(Y.shape[1]):
    scenario, hypothesis, phase, activity, cost_type = labels[j].split("#")
    hyp = ("A" if scenario.endswith("1") else "B") + hypothesis[-1]
    for r in np.flatnonzero(Y[:, j]):
        cell_list.append([hyp, phase, activity, cost_type, region_of_row[r], r % 240 + 1, Y[r, j]])
cells = pd.DataFrame(cell_list, columns=["hypothesis", "phase", "activity", "cost_type", "country", "sector", "usd"])

# unit footprints -> multipliers per million USD
unit_keys = []
for lab in pd.read_csv(UNIT_DIR / "Unit_Label.csv", header=None).iloc[0]:
    country, sector, name = lab.split("#")
    unit_keys.append((country, int(sector)))
unit_index = pd.MultiIndex.from_tuples(unit_keys, names=["country", "sector"])
raw = {}
for stressor in ["VA_Net_Surplus", "VA_Taxes_Production", "VA_Subsidies_Production",
                 "employment_skill_high", "employment_skill_middle", "employment_skill_low"]:
    stacked = pd.read_csv(UNIT_OUT / f"2021_{stressor}_T_BIFROST_Unit_Full_59_country.csv", header=None).to_numpy()
    matrix = stacked.reshape(len(unit_keys), N_ROWS).T
    raw[stressor] = pd.DataFrame({"world": matrix.sum(axis=0),
                                  "DNK": matrix[region_of_row == "DNK", :].sum(axis=0)}, index=unit_index)
M = pd.DataFrame(index=unit_index)
for where in ["world", "DNK"]:
    M["NOS_" + where] = raw["VA_Net_Surplus"][where] * kUSD_TO_MEUR
    M["TS_" + where] = (raw["VA_Taxes_Production"][where] + raw["VA_Subsidies_Production"][where]) * kUSD_TO_MEUR
    M["VA_" + where] = M["NOS_" + where] + M["TS_" + where]
    M["JOBS_" + where] = (raw["employment_skill_high"][where] + raw["employment_skill_middle"][where]
                          + raw["employment_skill_low"][where])
INDICATORS = list(M.columns)

# impacts of each cell under the article's classification
for k in INDICATORS:
    cells[k] = [(usd / 1e6) * M.loc[(c, s), k] for usd, c, s in zip(cells["usd"], cells["country"], cells["sector"])]
cells["group"] = np.where(cells["sector"] == ELECTRICITY_SECTOR, "electricity",
                          np.where(cells["cost_type"] == "Energy", "fuel", cells["cost_type"]))
total = cells.groupby("hypothesis")[["usd"] + INDICATORS].sum()

rows = []
for group, members, shock in [("electricity", ["electricity"], 20), ("energy (electricity + fuel)", ["electricity", "fuel"], 20),
                              ("fuel", ["fuel"], 20), ("CAPEX", ["CAPEX"], 50), ("OPEX", ["OPEX"], 20)]:
    g = cells[cells["group"].isin(members)].groupby("hypothesis")[["usd"] + INDICATORS].sum()
    share = 100 * g / total
    for hyp in share.index:
        row = {"hypothesis": hyp, "group": group, "share of total expenditure (%)": share.loc[hyp, "usd"]}
        for k in INDICATORS:
            row[f"share of {k} (%)"] = share.loc[hyp, k]
        row[f"shock applied (%)"] = shock
        for k in INDICATORS:
            row[f"effect of the shock on {k} (%)"] = shock * share.loc[hyp, k] / 100
        row["effect of the shock on total expenditure (%)"] = shock * share.loc[hyp, "usd"] / 100
        rows.append(row)
table = pd.DataFrame(rows)
table.to_csv(OUT_DIR / "cost_share_vs_impact_share.csv", index=False, float_format="%.3f")

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
print("Share of total expenditure and of each impact (%), classification of the article:")
print(table[["hypothesis", "group", "share of total expenditure (%)"] + [f"share of {k} (%)" for k in INDICATORS]]
      .round(1).to_string(index=False))
print("\nEffect of the shock (+50 % CAPEX; +20 % electricity / energy / fuel / OPEX) on total expenditure and on each impact (%):")
print(table[["hypothesis", "group", "shock applied (%)", "effect of the shock on total expenditure (%)"]
            + [f"effect of the shock on {k} (%)" for k in INDICATORS]].round(1).to_string(index=False))
