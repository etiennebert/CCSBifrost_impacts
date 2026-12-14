# Expected value-added, employment, and climate impacts of an offshore CCS system in Denmark

Replication code for:

> Berthet, E., Soytas, U., Ladenburg, J., & Morris, J. (2026). *Expected value-added, employment, and climate impacts of an offshore Carbon Capture Storage system in Denmark.* Manuscript under review.

## Overview

This repository contains the **code** used to estimate the direct and indirect value added (VA), employment, and greenhouse-gas impacts of the Danish BIFROST offshore Carbon Capture and Storage (CCS) project. The analysis couples bottom-up cost estimation with Multi-Regional Input-Output (MRIO) modelling based on the GLORIA database (v59, year 2021).

All **input data and output results** (cost vectors, MRIO outputs, figures, and Tableau workbooks) are archived on Zenodo:

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23930658.svg)](https://doi.org/10.5281/zenodo.23930658)


## Repository Structure

```
.
├── 1_BIFROST_Costs_Estimation/
│   ├── 2_Input_Vektor_Creation.yxmd      # Alteryx workflow: builds the BIFROST cost input vector
│   └── 3_Costs_Visualisation.yxmd        # Alteryx workflow: visualises cost breakdown (Figure 2)
│
├── 2_MRIOs/
│   └── Matlab_Scripts/
│       ├── GLORIA_extraction_VA.m        # Extracts the value-added components (compensation of employees, taxes,
│       │                                 #   subsidies, net operating surplus) from the GLORIA raw results
│       ├── GLORIA_BIFROST_Full.m         # Full Leontief inverse (L) multiplier analysis
│       └── GLORIA_BIFROST_Rank1.m        # First-order (rank-1, A matrix) approximation
│
├── 3_Results/
│   └── Alteryx_Flows/
│       ├── Agregation_Results.yxmd       # Aggregates full-model MRIO output
│       ├── Agregation_Results_Rank1.yxmd # Aggregates rank-1 MRIO output
│       └── Visualisation_results.yxmd    # Prepares data for Tableau visualisation
│
├── 4_Sensitivity_Proxy/                  # 2026 revision: choice of proxy industries and cost sensitivities
│   ├── Cost_sensitivity_unit/
│   │   ├── proxy_design.csv              # Cost item -> GLORIA concordance and the 24 alternative classifications (SI Table S13)
│   │   ├── build_unit_fd.py              # Builds the unit final-demand matrix (39,360 rows x 65 columns, 1 M USD per column)
│   │   ├── Input_Vektor_Unit_USD.csv     # The unit final-demand matrix
│   │   ├── Unit_Label.csv                # Its column labels
│   │   └── README.md                     # How the unit-footprint approach works
│   ├── MRIO_sensitivity_unit/
│   │   ├── GLORIA_BIFROST_Unit_Full.m    # The two Matlab scripts above with three lines changed (unit matrix in, unit outputs out)
│   │   ├── GLORIA_BIFROST_Unit_Rank1.m
│   │   └── run_unit.bat                  # Runs both unit scripts in matlab -batch (~6 min)
│   └── Results_sensitivity_proxy/
│       ├── proxy_sensitivity.py          # Reproduces the published results from the unit footprints (machine precision),
│       │                                 #   then SI Tables S13-S16 and Figure S2
│       ├── proxy_uncertainty_by_phase.py # Results by hypothesis and project phase with Monte-Carlo ranges over the
│       │                                 #   admissible classifications: Fig. 8, Figure S3 and SI Table S15c
│       ├── cost_share_vs_impact_share.py # Share of total cost vs share of each impact by group of cost items, and the
│       │                                 #   effect of +50% CAPEX or ±20% electricity on the totals (Section 6, SI Table S18)
│       └── *.csv, *.xlsx, *.png          # Outputs of the three scripts
│
├── 5_Literature_Comparison/              # 2026 revision: emission ratio vs the published literature
│   ├── literature_comparison.py          # Fig. 7; the values plotted, with their sources, are typed in the script
│   ├── make_table_s17.py                 # SI Table S17 (Word table)
│   └── *.csv, Figure_literature_comparison.png
│
├── 6_Compensation_Employees/             # 2026 revision: definition of value added
│   ├── compensation_of_employees.py      # SI Table S19: compensation of employees vs the value added reported
│   └── compensation_of_employees.csv
│
├── LICENSE
└── README.md
```

## Workflow

The replication pipeline has three main stages, each reading the outputs of the previous one; three further analyses were added in the 2026 revision.

1. **Cost estimation** — Alteryx workflows in `1_BIFROST_Costs_Estimation/` construct the BIFROST project cost vector from engineering estimates and map expenditures to GLORIA sectors and countries. Input data are available on [Zenodo](https://doi.org/10.5281/zenodo.23930658) under `1. BIFROST Costs estimation/`.

2. **MRIO analysis** — Matlab scripts in `2_MRIOs/Matlab_Scripts/` load the GLORIA Leontief inverse (or technology matrix) and stressor satellite accounts, then multiply the cost vector through the global supply chain to obtain VA, employment, and GHG footprints per sector per country. The scripts compute results for both the full Leontief inverse (`GLORIA_BIFROST_Full.m`) and the first-order approximation (`GLORIA_BIFROST_Rank1.m`). `GLORIA_extraction_VA.m` pre-processes the value-added stressor matrices from the raw GLORIA results: taxes on production, subsidies on production and net operating surplus, which make up the VA reported in the article, and compensation of employees, used only for SI Table S19.

3. **Results aggregation and visualisation** — Alteryx flows in `3_Results/Alteryx_Flows/` aggregate the raw MRIO output into summary tables and prepare data for Tableau figures. Output databases and figures are available on [Zenodo](https://doi.org/10.5281/zenodo.23930658) under `3. Results/`.

4. **Proxy-sector sensitivity (2026 revision)** — Python scripts in `4_Sensitivity_Proxy/` quantify the influence of the cost-item-to-GLORIA classification. The Leontief model is linear in final demand, so the Matlab scripts are run once on a matrix of unit demands (`build_unit_fd.py` -> `run_unit.bat`), and `proxy_sensitivity.py` recombines the resulting unit footprints: it first reproduces the published results exactly (largest relative deviation ~1e-14, an independent check of the whole pipeline) and then evaluates the 24 alternative classifications one at a time, in groups, as an exact min-max envelope over all 1,259,712 combinations, and as a 10,000-draw Monte-Carlo (SI Tables S13-S16, Figure S2). `proxy_uncertainty_by_phase.py` splits the same ranges by project phase (Fig. 8, Figure S3); the probability given to each candidate industry is a command-line argument (SI Table S15c). `cost_share_vs_impact_share.py` gives the exact effect of a change in one group of cost items on the project totals (Section 6, SI Table S18).

5. **Comparison with the literature (2026 revision)** — `5_Literature_Comparison/literature_comparison.py` draws Fig. 7: panel (a) compares BIFROST's emissions with the ship-based Danish chains of Emborg et al. (2024), which have the same system boundary; panel (b) reproduces, for context only, the net-stored share of the captured CO2 printed in Table 6 of the review by Emborg et al. (2026) for the chains transported by ship and/or pipeline. The two panels report different indicators and are not directly comparable. `make_table_s17.py` builds SI Table S17.

6. **Compensation of employees (2026 revision)** — `6_Compensation_Employees/compensation_of_employees.py` reports the compensation of employees generated by the project next to the VA reported in the article (SI Table S19), from the outputs of `GLORIA_BIFROST_Full.m` for the stressor `VA_Compensation_Employees`.

## How to Reproduce

### Step 1 — Obtain the data

1. Download the input data and output results from the Zenodo archive: <https://doi.org/10.5281/zenodo.23930658>.
2. Download the GLORIA MRIO database (v59) from <https://ielab.info/resources/gloria>.

### Step 2 — Configure local paths

The Matlab scripts contain hardcoded paths that must be adapted to your local environment. In each `.m` file, update the following variables:

| Variable | Description |
|----------|-------------|
| `wd.hd` | Root directory of your GLORIA MRIO data |
| `y.bifrost` | Directory containing the BIFROST cost input vector |
| `wd.hd_sa` | Directory for MRIO output files |

Similarly, the Alteryx workflows (`.yxmd`) contain input/output paths that must be adjusted to match your local directory structure.

The Python scripts of `4_Sensitivity_Proxy/` find their inputs relative to a data root laid out as the authors' working folder: `<root>/4. Costs/` (`0_GLORIA_ReadMe_057.xlsx`, `2_BIFROST_Input_Vektor_Label.csv`), `<root>/5. MRIOs/2. Input Vektor/` (`Input_Vektor_USD.csv`, and `Sensitivity_Unit/` with the unit matrix, `Unit_Label.csv` and `proxy_design.csv`) and `<root>/5. MRIOs/4. Output/` (Matlab outputs, with `sensitivity_unit/` for the unit run). The data root is the folder two levels above each script: place `build_unit_fd.py` in `<root>/5. MRIOs/2. Input Vektor/Sensitivity_Unit/` and the three scripts of `Results_sensitivity_proxy/` in a folder such as `<root>/6. Results/4. Sensitivity_Proxy/`, or edit the `CCS = ...` line at the top of each script. In the Zenodo archive, `4. Costs/` and `5. MRIOs/` correspond to `1. BIFROST Costs estimation/` and `2. MRIOs/`. Outputs are written next to each script. `compensation_of_employees.py` accepts both folder layouts and takes the data root as an argument.

### Step 3 — Run the pipeline

1. Run the Alteryx workflows in `1_BIFROST_Costs_Estimation/` to generate the cost input vector.
2. Run `GLORIA_extraction_VA.m` to prepare the value-added stressor matrices (if not using pre-computed `.mat` files from the GLORIA database).
3. Run `GLORIA_BIFROST_Full.m` and `GLORIA_BIFROST_Rank1.m` to obtain the MRIO results.
4. Run the Alteryx flows in `3_Results/Alteryx_Flows/` to aggregate results and prepare visualisation data.
5. Open the Tableau workbooks (available on [Zenodo](https://doi.org/10.5281/zenodo.23930658)) to generate Figures 3–6.
6. *(Revision)* Proxy-sector sensitivity: `python build_unit_fd.py`, then `run_unit.bat`, then `python proxy_sensitivity.py` (~1 min; the first table it prints is the reproduction check against the outputs of step 3). Then `python proxy_uncertainty_by_phase.py [equal|50-35-15|70-20-10|20-40-40]` (default `equal`; the three numbers are the probabilities of the industry used in the article and of its first and second alternative, see SI Table S15c) and `python cost_share_vs_impact_share.py` (a few seconds each).
7. *(Revision)* Literature comparison: `python literature_comparison.py`, then `python make_table_s17.py`, both run from `5_Literature_Comparison/` (no input files needed).
8. *(Revision)* Compensation of employees: `python compensation_of_employees.py <data root>` (needs the output of step 3 for the stressor `VA_Compensation_Employees`).

## Data Requirements

| Dataset | Source | Notes |
|---------|--------|-------|
| GLORIA MRIO v59 (year 2021) | <https://ielab.info/resources/gloria> | Freely available; required for Step 2 |
| BIFROST cost data & MRIO outputs | [Zenodo (DOI: 10.5281/zenodo.23930658)](https://doi.org/10.5281/zenodo.23930658) | Input vectors, labels, output CSVs, and figures |

## Software

| Tool | Version | Purpose |
|------|---------|---------|
| Matlab | R2023b+ | MRIO matrix computations |
| Alteryx Designer | 2024.1+ | Data wrangling and cost vector construction |
| Tableau Desktop | 2024.1+ | Figure generation |
| Python | 3.10+ (numpy, pandas, openpyxl, matplotlib; python-docx for `make_table_s17.py`) | Analyses added in the 2026 revision |


## Citation

If you use this code or data, please cite the accompanying paper and the Zenodo data archive:

**Data and code:**
> Berthet, E., Soytas, U., Ladenburg, J., & Morris, J. (2026). Replication data and code for: Expected value-added, employment, and climate impacts of an offshore CCS system in Denmark [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.23930658>
