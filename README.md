# systematic_analysis

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/version-1.0.0-blue)

Python tool and Google Colab notebooks for **reproducible retrieval, incremental deduplication, rule-based screening, and full-text PDF analysis** of open-access scientific literature through the [DOAJ API](https://doaj.org/api/v3/docs).

The case study targets doped hydrotalcites / layered double hydroxides (LDH) with **La, Ca, Mn, and Ni** for NOx catalysis.

## Table of Contents

- [Workflow](#workflow)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Output](#output)
- [Dataset Access](#dataset-access)
- [Project Structure](#project-structure)
- [Customization](#customization)
- [Tests](#tests)
- [Limitations](#limitations)
- [Versions](#versions)
- [Citation](#citation)
- [License](#license)

## Workflow

```mermaid
flowchart LR
    A[DOAJ API] --> B["Retrieval and scoring<br/>(hydrolit)"]
    B --> C["Incremental<br/>deduplication"]
    C --> D["Full-text PDF<br/>screening"]
    D --> E["Manual eligibility<br/>review"]
```

| Component | Purpose |
| :--- | :--- |
| `hydrolit` CLI package and [`AnalisysDataInvestigation.ipynb`](notebooks/AnalisysDataInvestigation.ipynb) | Query DOAJ, filter by year, deduplicate records, apply rule-based indicators, compute `Relevance_Score` (0–4), and export to Excel. |
| [`ComparacionExcel.ipynb`](notebooks/ComparacionExcel.ipynb) | Compare a new Excel export against prior reference spreadsheets by DOI and normalized title to isolate unique records. |
| [`AnalisysPDF.ipynb`](notebooks/AnalisysPDF.ipynb) | Scan full-text PDFs in Google Drive with PyMuPDF (`fitz`) for base materials, dopants, catalysis, experimental conditions, synthesis/preparation terms, and multilingual keywords. |

## Requirements

- Python 3.10 or later (for the `hydrolit` package and `pytest`)
- Git
- Internet connection (for DOAJ API queries)
- Google Colab and Google Drive access (to run `AnalisysPDF.ipynb` and `ComparacionExcel.ipynb` as originally written)

## Installation

### Windows (PowerShell)

```powershell
git clone https://github.com/Investigacion26/systematic_analysis.git
cd systematic_analysis
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

> [!TIP]
> If PowerShell blocks the activation script, run this once and try again:
>
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

### macOS / Linux

```bash
git clone https://github.com/Investigacion26/systematic_analysis.git
cd systematic_analysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Usage

### 1. DOAJ retrieval and rule-based scoring (`hydrolit`)

Quick test (50 results per query):

```bash
python -m hydrolit.cli --max-items 50
```

Full run:

```bash
python -m hydrolit.cli --max-items 2000 --out data/filtered_hydrotalcite.xlsx
```

| Option | Default | Description |
| :--- | :--- | :--- |
| `--max-items` | `2000` | Maximum number of results retrieved per query |
| `--out` | `data/filtered_hydrotalcite.xlsx` | Output Excel file |

### 2. Incremental deduplication

1. Open [`notebooks/ComparacionExcel.ipynb`](notebooks/ComparacionExcel.ipynb) in Google Colab.
2. Upload the new Excel file (e.g., containing `new` or `nuevo` in the filename) and the previous reference Excel files.
3. The notebook builds canonical keys (`DOI::...` first, with a fallback to `TITLE::...`, normalized without accents or punctuation).
4. It exports `unique_records_from_<name>_<timestamp>.xlsx` with the sheets `summary`, `unique_rows`, and `duplicates_in_others`.

### 3. Full-text PDF screening

1. Open [`notebooks/AnalisysPDF.ipynb`](notebooks/AnalisysPDF.ipynb) in Google Colab and mount Google Drive at `/content/drive`.
2. Place the PDFs in `/content/drive/MyDrive/ArticulosPDF` (or update `pdf_folder`).
3. Run `analyze_pdfs()` to sanitize control characters and export `pdf_analysis.xlsx`.

## How It Works

1. **Query building:** each main keyword is combined with dopant terms (`<keyword> AND (La OR Lanthanum OR Ca OR ...)`).
2. **Collection:** results are retrieved from DOAJ page by page, with retry/backoff handling where configured.
3. **Cleaning and cross-run deduplication:** records are filtered by publication year, deduplicated within the run, and optionally compared against prior spreadsheets via `ComparacionExcel.ipynb`.
4. **Filtering and scoring:** records are evaluated against domain rules and assigned a `Relevance_Score` in [0, 4] (sum of four binary indicators).
5. **Full-text inspection:** candidate PDFs are scanned page by page in `AnalisysPDF.ipynb` before the final manual eligibility review.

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
| `Relevance_Score` | Integer sum (0–4) of the four binary indicators |

### PDF analysis export (`pdf_analysis.xlsx`)

Each row corresponds to one page.

| Column | Description |
| :--- | :--- |
| `PDF`, `Page` | File name and page number |
| `Hydrotalcite`, `Dopant`, `Combo` | Material and dopant flags |
| `Catalysis`, `Experiment`, `Preparation` | Topic flags |
| `CountryMatch` | Country match flag |
| `Extract` | 500-character text extract |

## Dataset Access

Because the generated Excel dataset is relatively small, it is not archived as a separate dataset on Zenodo. The structured bibliographic records from the case study are publicly accessible on Google Drive:

📊 [**Case study dataset (.xlsx)**](https://docs.google.com/spreadsheets/d/1NMujoN1NAKqOz1NLOhK40Q7sbtx5zKKL/edit?usp=sharing)

## Project Structure

```text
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
```

## Customization

| Target | Where to configure |
| :--- | :--- |
| Search terms, dopants, combinations, and year ranges (package) | `src/hydrolit/config.py` |
| Full-text scans | Top filter blocks of `notebooks/AnalisysPDF.ipynb` |

## Tests

```bash
pip install pytest
pytest
```

## Limitations

- Retrieval covers DOAJ open-access metadata only; results depend on API availability, pagination limits, and query date.
- Metadata screening operates on titles and abstracts. PDF screening operates page by page using regex rules, without `Relevance_Score` calculation.
- `ComparacionExcel.ipynb` relies on heuristic DOI/title column detection and title normalization, so edge cases with missing DOIs should be audited.

> [!WARNING]
> Legacy regex `combo_patterns` in the Colab notebooks are order-sensitive. Use the refactored set-based logic in `hydrolit` for reproducible runs.

## Versions

| Version | Description |
| :--- | :--- |
| `v1.0.0` | Refactored `hydrolit` package with `Relevance_Score`, DOI deduplication, and accompanying `ComparacionExcel.ipynb` and `AnalisysPDF.ipynb` notebooks. |
| `v0.1.0-colab` | Initial Colab retrieval notebook. |

## Citation

If you use this software, please cite the tagged release of the source code archived on Zenodo (see [`CITATION.cff`](CITATION.cff)):

> Gutiérrez, J., Fonnegra, R. D., Alarcón, E. A., & Amaya-Bustos, S. L. (2026). *systematic_analysis* (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.<RECORD_ID>

## License

Released under the MIT License. See [`LICENSE`](LICENSE).