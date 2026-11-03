import random
import time

import pandas as pd
from tqdm import tqdm

from . import config, filters
from .doaj_client import query_doaj


def build_queries(main_kws, dopants):
    dopant_or = " OR ".join(sorted(set(dopants)))
    return sorted({f"{m} AND ({dopant_or})" for m in main_kws})


def collect(max_items=config.MAX_ITEMS_PER_QUERY):
    results = []
    for q in tqdm(build_queries(config.MAIN_KW_EN, config.DOPANTS_EN), desc="DOAJ"):
        results.extend(query_doaj(q, max_items=max_items))
        time.sleep(random.uniform(*config.SLEEP_RANGE))
    return pd.DataFrame(results)


def clean(df, year_min=config.YEAR_MIN, year_max=config.YEAR_MAX):
    df = df.copy()
    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df = df[df["year"].between(year_min, year_max)]
    df["title_norm"] = (df["title"].fillna("").str.lower()
                        .str.replace(r"\s+", " ", regex=True).str.strip())
    df["doi_norm"] = df["doi"].fillna("").str.lower().str.strip()
    con_doi = df[df["doi_norm"] != ""].drop_duplicates("doi_norm")  # corrige el bug de DOI vacío
    sin_doi = df[df["doi_norm"] == ""]
    return pd.concat([con_doi, sin_doi]).drop_duplicates("title_norm")


def apply_filters(df):
    text = df["title"].fillna("") + " " + df["abstract"].fillna("")
    is_ht = text.map(filters.contains_hydrotalcite)
    df = df.assign(
        has_dopant=is_ht & text.map(filters.contains_dopant),
        has_combo=is_ht & text.map(filters.contains_combo),
        has_catalysis=is_ht & text.map(filters.contains_catalysis),
        has_experiment=is_ht & text.map(filters.contains_experiment),
    )
    mask = df[["has_dopant", "has_combo", "has_catalysis", "has_experiment"]].any(axis=1)
    return df[mask].copy()


def run(out_path, max_items=config.MAX_ITEMS_PER_QUERY):
    raw = collect(max_items)
    print("Brutos:", len(raw))
    cleaned = clean(raw)
    print("Tras año + dedup:", len(cleaned))
    filtered = apply_filters(cleaned)
    print("Tras filtros:", len(filtered))
    filtered.to_excel(out_path, index=False)   # lo que faltaba en Colab
    return filtered