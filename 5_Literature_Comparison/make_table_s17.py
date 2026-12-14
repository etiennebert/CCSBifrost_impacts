"""Builds Table_S17_redone.docx: SI Table S17 redone around the fifteen studies of the figure's
right panel. The value column is the "Net-stored [%]" column of Table 6 in Emborg et al. (2026),
reproduced EXACTLY AS PRINTED (three entries are printed there as fractions -> footnote a);
transport modes and distances from the review's Table 5. Nothing is derived or transformed.
Values are cross-checked programmatically against emborg2026_table6_net_stored.csv."""
import docx
import pandas as pd
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

CAPTION = ("Table S17: CCS value-chain efficiency — the net-stored share of the CO₂ captured — as "
           "printed in Table 6 of the systematic review by Emborg et al. (2026), for the chains whose CO₂ "
           "is transported by ship and/or pipeline (modes and distances from their Table 5). Four further "
           "studies reporting the column are excluded: Facchino et al. (2022) and Štefanica et al. (2016), "
           "no ship or pipeline transport within the system boundary; Burger et al. (2024), truck-dominated "
           "chains; Mio et al. (2023), transport mode not specified. For reference, this study’s "
           "transport-and-storage chain — which receives the CO₂ after capture — emits 2.3–2.8% "
           "(Scopes 1 and 2) and 9.3–10.4% (Scopes 1–3) of the CO₂ permanently stored (Section 4.4).")

HEADER = ["Source", "CO₂ source", "CO₂ transport", "Net stored (% of CO₂ captured), as printed"]

ROWS = [  # figure order (panel b, top to bottom); value cells verbatim from Table 6
    ("Lacy et al. (2015)",                    "NGCC power",          "pipeline, 91.5 km (onshore, EOR)", "21–36%"),
    ("Kev et al. (2023)",                     "coal power",          "pipeline, 850 km",                 "27–36%"),
    ("Xie et al. (2023)",                     "coal-to-liquid",      "pipeline",                         "28–57%"),
    ("Kim et al. (2019)",                     "coal power",          "pipeline, 100 km",                 "0.64 a"),
    ("Iribarren et al. (2013)",               "coal power",          "pipeline, 680 km",                 "56–73%"),
    ("Volkart et al. (2013)",                 "power and cement",    "pipeline, 200–400 km",        "39–92%"),
    ("Yang et al. (2019)",                    "coal power",          "pipeline, 200 km",                 "62–77%"),
    ("Young et al. (2019)",                   "various processes",   "pipeline, 588 km b",               "62–82%"),
    ("Troy et al. (2016)",                    "coal power",          "pipeline, 400 km",                 "74–77%"),
    ("Haran et al. (2023)",                   "coal power",          "pipeline, 200 km",                 "79–83%"),
    ("Boakes et al. (2023)",                  "waste incineration",  "ship, 470 km",                     "0.9 a"),
    ("Shu et al. (2023)",                     "cement, steel, NGCC", "on-/offshore pipelines, 1,000 km", "88–95%"),
    ("Lerche Raadal and Saur Modahl (2022)",  "steam production",    "ship, 700 km + offshore pipeline b", "87–97%"),
    ("Bisinella et al. (2022)",               "waste-to-energy",     "ship, 1,150 km",                   "0.95 a"),
    ("Bisinella et al. (2021)",               "waste-to-energy",     "ship, 1,000 km",                   "94–98%"),
]

NOTES = ("a Printed in Table 6 as a fraction of the captured CO₂ (0.64 = 64%, 0.9 = 90%, 0.95 = 95%).   "
         "b As tabulated in the review’s Table 5; the paper itself does not restate it (Young et al.: "
         "pipeline transport confirmed in the paper, the distance only in Table 5; Lerche Raadal and Saur "
         "Modahl: the conference paper defers the chain description to its underlying report).")

# ---- cross-check every value cell against the figure's CSV, character for character -------------
csv = pd.read_csv("emborg2026_table6_net_stored.csv")
csv = csv[csv["plotted in panel (b)"]]
printed = {s.split(" - ")[0].replace("&", "and"): p for s, p in zip(csv["study"], csv["as printed in Table 6"])}
for src, _, _, val in ROWS:
    key = (src.replace("(", "").replace(")", "").replace("Lerche Raadal and Saur Modahl", "Lerche Raadal and Saur")
              .replace("Stefanica", "Stefanica").strip())
    want = printed[key]
    got = val.replace(" a", "").replace("–", "-")
    assert got == want, f"{src}: table '{got}' != CSV '{want}'"
print(f"cross-check: {len(ROWS)} value cells match the CSV verbatim")

doc = docx.Document()
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(10)

p = doc.add_paragraph()
r = p.add_run(CAPTION)
r.font.size = Pt(9.5)

t = doc.add_table(rows=1 + len(ROWS), cols=len(HEADER))
t.style = "Table Grid"
for j, h in enumerate(HEADER):
    cell = t.rows[0].cells[j]
    cell.text = ""
    run = cell.paragraphs[0].add_run(h)
    run.bold = True
    run.font.size = Pt(9)
    run.font.name = "Times New Roman"
for i, row in enumerate(ROWS, start=1):
    for j, v in enumerate(row):
        cell = t.rows[i].cells[j]
        cell.text = ""
        run = cell.paragraphs[0].add_run(v)
        run.font.size = Pt(9)
        run.font.name = "Times New Roman"
        if j == 3:
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

p2 = doc.add_paragraph()
r2 = p2.add_run(NOTES)
r2.font.size = Pt(8.5)
r2.italic = True

doc.save("Table_S17_redone.docx")
print("written Table_S17_redone.docx")
