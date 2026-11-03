import re
from . import config


def _compile(terms, ignore_case=True):
    # (?<!\w)...(?!\w) en vez de \b: funciona con "°C" y escapa caracteres especiales
    alt = "|".join(re.escape(t) for t in sorted(terms, key=len, reverse=True))
    return re.compile(rf"(?<!\w)(?:{alt})(?!\w)", re.IGNORECASE if ignore_case else 0)


_SYMBOLS = [d for d in config.DOPANTS_EN if len(d) == 2]
_NAMES = [d for d in config.DOPANTS_EN if len(d) > 2]

HYDROTALCITE = _compile(config.MAIN_KW_EN)
DOPANT_SYMBOL = _compile(_SYMBOLS, ignore_case=False)  # "La" ≠ "la"
DOPANT_NAME = _compile(_NAMES)
CATALYSIS = _compile(config.CATALYSIS_KW)
EXPERIMENT = _compile(config.EXPERIMENT_KW)
COMBOS = [re.compile(r"(?<!\w)" + r".*?".join(c) + r"(?!\w)") for c in config.DOPANT_COMBOS]


def _ok(text):
    return isinstance(text, str) and text.strip() != ""


def contains_hydrotalcite(t): return _ok(t) and bool(HYDROTALCITE.search(t))
def contains_dopant(t): return _ok(t) and bool(DOPANT_SYMBOL.search(t) or DOPANT_NAME.search(t))
def contains_combo(t): return _ok(t) and any(p.search(t) for p in COMBOS)
def contains_catalysis(t): return _ok(t) and bool(CATALYSIS.search(t))
def contains_experiment(t): return _ok(t) and bool(EXPERIMENT.search(t))