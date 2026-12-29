# systematic_analysis

Python tool and Google Colab notebooks for reproducible retrieval, incremental
deduplication, rule-based screening, and full-text PDF analysis of open-access
scientific literature through the [DOAJ API](https://doaj.org/api/v3/docs). The
case study targets doped hydrotalcites / layered double hydroxides (LDH) with
La, Ca, Mn, and Ni for NOx catalysis.

The workflow combines:
1. A CLI package (`hydrolit`) and retrieval notebook (`AnalisysDataInvestigation.ipynb`)
   that query DOAJ, filter by year, deduplicate records, apply rule-based
   indicators, compute `Relevance_Score` (0–4), and export to Excel.
2. An incremental comparison notebook (`ComparacionExcel.ipynb`) that compares a
   new Excel export against prior reference spreadsheets by DOI and normalized
   title to isolate unique records.
3. A PDF screening notebook (`AnalisysPDF.ipynb`) that scans full-text PDFs in
   Google Drive using PyMuPDF (`fitz`) for base materials, dopants, catalysis,
   experimental conditions, synthesis/preparation terms, and multilingual keywords.

## Requirements

- Python 3.10 or later (for the `hydrolit` package and `pytest`)
- Git
- Internet connection (for DOAJ API queries)
- Google Colab + Google Drive access (for running `AnalisysPDF.ipynb` and
  `ComparacionExcel.ipynb` as originally written)

## Installation

### Windows (PowerShell)

```powershell
git clone [https://github.com/Investigacion26/systematic_analysis.git](https://github.com/Investigacion26/systematic_analysis.git)
cd systematic_analysis
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .

If PowerShell blocks the activation script, run this once and try again:
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

macOS / Linux
git clone [https://github.com/Investigacion26/systematic_analysis.git](https://github.com/Investigacion26/systematic_analysis.git)
cd systematic_analysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

Usage
1. DOAJ retrieval & rule-based scoring (hydrolit)
Quick test (50 results per query):
python -m hydrolit.cli --max-items 50

Full run:
python -m hydrolit.cli --max-items 2000 --out data/filtered_hydrotalcite.xlsx

Option	        Default	                            Description
--max-items	      2000	                               Maximum number of results retrieved per query
--out	            data/filtered_hydrotalcite.xlsx	    Output Excel file

Incremental deduplication (notebooks/ComparacionExcel.ipynb)
Open notebooks/ComparacionExcel.ipynb in Google Colab.

Upload the new Excel file (e.g., containing new/nuevo in the filename) and
previous reference Excel files.

The notebook builds canonical keys (DOI::... first, fallback
TITLE::... normalized without accents/punctuation) and exports
unique_records_from_<name>_<timestamp>.xlsx with sheets: summary,
unique_rows, and duplicates_in_others.

Full-text PDF screening (notebooks/AnalisysPDF.ipynb)
Open notebooks/AnalisysPDF.ipynb in Google Colab and mount Google Drive at
/content/drive.

Place PDFs in /content/drive/MyDrive/ArticulosPDF (or update pdf_folder).

Run analyze_pdfs() to sanitize control characters and export
pdf_analysis.xlsx (page-level flags for Hydrotalcite, Dopant, Combo,
Catalysis, Experiment, Preparation, CountryMatch, and a 500-char
Extract).


How it works
Query building: each main keyword is combined with dopant terms
(<keyword> AND (La OR Lanthanum OR Ca OR ...)).

Collection: results are retrieved from DOAJ page by page with retry/backoff
handling where configured.

Cleaning & cross-run deduplication: records are filtered by publication
year, deduplicated within the run, and optionally compared against prior
spreadsheets via ComparacionExcel.ipynb.

Filtering & scoring: records are evaluated against domain rules and
assigned Relevance_Score in [0, 4] (sum of the four binary indicators).

Full-text inspection: candidate PDFs are scanned page by page in
AnalisysPDF.ipynb before final manual eligibility review.

## Output

### DOAJ screening export (`.xlsx`)

| Column | Description |
| :--- | :--- |
| `source`, `journal` | Data source (`DOAJ`) and journal title |
| `title`, `authors`, `year`, `abstract` | Bibliographic metadata |
| `doi`, `url` | Identifiers and link |
| `has_dopant` | Mentions at least one target element (`La`, `Ca`, `Mn`, `Ni`) |
| `has_combo` | Mentions two or more target elements / combinations |
| `has_catalysis` | Mentions catalysis / NOx terms |
| `has_experiment` | Mentions experimental conditions |
| `Relevance_Score` | Integer sum (`0–4`) of the four binary indicators |

PDF analysis export (pdf_analysis.xlsx)
Page-level rows containing PDF, Page, Hydrotalcite, Dopant, Combo,
Catalysis, Experiment, Preparation, CountryMatch, and Extract.

Dataset Access
Because the generated Excel dataset is relatively small, it is not archived as
a separate dataset on Zenodo. Instead, the structured bibliographic records
from the case study are publicly accessible on Google Drive:

Case study dataset (.xlsx):
https://docs.google.com/spreadsheets/d/1NMujoN1NAKqOz1NLOhK40Q7sbtx5zKKL/edit?usp=sharing&ouid=116111546654260460121&rtpof=true&sd=true

Project structure

systematic_analysis/
├── data/                               # local/ignored data artifacts
├── docs/assets/                        # diagrams / README images (optional)
├── notebooks/
│   ├── AnalisysDataInvestigation.ipynb # DOAJ retrieval & scoring notebook
│   ├── AnalisysPDF.ipynb               # PyMuPDF full-text screening notebook
│   └── ComparacionExcel.ipynb          # multi-file Excel deduplicator
├── src/hydrolit/
│   ├── __init__.py
│   ├── cli.py                          # command-line entry point
│   ├── config.py                       # keywords, dopants, year range
│   ├── doaj_client.py                  # DOAJ API client
│   ├── filters.py                      # regex-based detection & scoring
│   └── pipeline.py                     # collect, clean, filter, export
├── tests/
│   └── test_filters.py                 # unit tests
├── .gitignore
├── CITATION.cff
├── LICENSE
├── pyproject.toml
├── README.md
└── requirements.txt
```[cite: 2]


Customization
Search terms, dopants, combinations, and year ranges are configured in
src/hydrolit/config.py for the package, and in the top filter blocks of
notebooks/AnalisysPDF.ipynb for full-text scans.

Tests
pip install pytest
pytest


Limitations
Retrieval covers DOAJ open-access metadata only; results depend on API
availability, pagination limits, and query date.

Metadata screening operates on titles and abstracts; PDF screening operates
page by page using regex rules (without Relevance_Score calculation).

ComparacionExcel.ipynb relies on heuristic DOI/title column detection and
title normalization, so edge cases with missing DOIs should be audited.

Legacy regex combo_patterns in the Colab notebooks are order-sensitive; use
the refactored hydrolit set-based logic for reproducible runs.

Versions
v0.1.0-colab: initial Colab retrieval notebook.

v1.0.0: refactored hydrolit package with Relevance_Score, DOI
deduplication, and accompanying ComparacionExcel.ipynb and
AnalisysPDF.ipynb notebooks.

Citation
If you use this software, please cite the tagged release of the source code
archived on Zenodo (see CITATION.cff):

Gutiérrez, J., Fonnegra, R. D., Alarcón, E. A., & Amaya-Bustos, S. L. (2026).
systematic_analysis (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.<RECORD_ID>


License
MIT. See LICENSE.