# systematic_analysis

Python tool for a reproducible, systematic search of open-access literature
through the [DOAJ API](https://doaj.org/api/v3/docs). The case study targets
doped hydrotalcites / layered double hydroxides (LDH) with La, Ca, Mn and Ni
for NOx catalysis.

The pipeline builds search queries from configurable keyword lists, collects
results, removes duplicates, filters by publication year, and flags each
article by keyword group (dopants, dopant combinations, catalysis, experimental
conditions). Results are exported to Excel.

## Requirements

- Python 3.10 or later
- Git
- Internet connection (the tool queries the DOAJ public API)

## Installation

### Windows (PowerShell)

```powershell
git clone https://github.com/TU_USUARIO/systematic_analysis.git
cd systematic_analysis
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

If PowerShell blocks the activation script, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

### macOS / Linux

```bash
git clone https://github.com/TU_USUARIO/systematic_analysis.git
cd systematic_analysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Usage

Quick test (50 results per query):

```bash
python -m hydrolit.cli --max-items 50
```

Full run:

```bash
python -m hydrolit.cli --max-items 2000 --out data/filtered_hydrotalcite.xlsx
```

| Option | Default | Description |
|---|---|---|
| `--max-items` | 2000 | Maximum number of results retrieved **per query** |
| `--out` | `data/filtered_hydrotalcite.xlsx` | Output Excel file |

A full run sends one request per page for each query and waits between
requests to avoid overloading the API, so it can take a while.

## How it works

1. **Query building**: each main keyword is combined with the dopant terms
   (`<keyword> AND (La OR Lanthanum OR Ca OR ...)`).
2. **Collection**: results are retrieved from DOAJ page by page.
3. **Cleaning**: articles are restricted to the 2014–2026 range and
   deduplicated by DOI and by normalized title.
4. **Filtering**: only articles whose title or abstract mention
   hydrotalcite/LDH are kept, and each one is flagged by keyword group.
   Articles with at least one flag are exported.

## Output

Excel file with one row per article:

| Column | Description |
|---|---|
| `source` | Data source (DOAJ) |
| `title`, `authors`, `year`, `abstract` | Bibliographic metadata |
| `doi`, `url` | Identifiers and link |
| `has_dopant` | Mentions at least one dopant (La, Ca, Mn, Ni) |
| `has_combo` | Mentions a relevant dopant combination |
| `has_catalysis` | Mentions catalysis / NOx terms |
| `has_experiment` | Mentions experimental conditions |

## Customization

Search terms, dopants, dopant combinations and the year range are defined in
`src/hydrolit/config.py`. Edit that file to adapt the tool to another material
or topic.

## Project structure

```
systematic_analysis/
├── src/hydrolit/
│   ├── config.py        # keywords, dopants, year range
│   ├── doaj_client.py   # DOAJ API client
│   ├── filters.py       # regex-based detection
│   ├── pipeline.py      # collect, clean, filter, export
│   └── cli.py           # command-line entry point
├── tests/               # unit tests
├── notebooks/           # original Colab notebook
├── requirements.txt
└── pyproject.toml
```

## Tests

```bash
pip install pytest
pytest
```

## Limitations

- Only DOAJ is queried, so results cover open-access journals only.
- Keyword matching is applied to titles and abstracts, not to full texts.
- Results depend on the DOAJ index at the time of the search; record the
  execution date when reporting results.

## Versions

- `v0.1.0-colab`: original Colab notebook code, as first used for the search.
- `v1.0.0`: refactored package with fixes (URL encoding, DOI deduplication,
  regex false positives, Excel export).

## Citation

If you use this software, please cite it (see `CITATION.cff`):

> Gutiérrez Díaz, J. M, Amaya-Bustos, S. L., & Alarcón, E. A. (2026). *systematic_analysis* (v1.0.0). Zenodo. https://doi.org/XX.XXXX/zenodo.XXXXXXX

## Contributing

Commits follow the [Conventional Commits](https://www.conventionalcommits.org/)
specification (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`).

## License

MIT. See `LICENSE`.