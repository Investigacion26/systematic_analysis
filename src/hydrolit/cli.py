import argparse
from pathlib import Path
from . import config
from .pipeline import run


def main():
    p = argparse.ArgumentParser(description="Revisión sistemática de literatura (DOAJ) sobre hidrotalcitas")
    p.add_argument("--out", default="data/filtered_hydrotalcite.xlsx")
    p.add_argument("--max-items", type=int, default=config.MAX_ITEMS_PER_QUERY)
    a = p.parse_args()
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    run(a.out, a.max_items)


if __name__ == "__main__":
    main()