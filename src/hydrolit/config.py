"""Parámetros de búsqueda (términos, dopantes, rango de años)."""

MAX_ITEMS_PER_QUERY = 2000
SLEEP_RANGE = (1.0, 2.5)
YEAR_MIN, YEAR_MAX = 2014, 2026

DOPANTS_EN = ["La", "Lanthanum", "Ca", "Calcium",
              "Mn", "Manganese", "Ni", "Nickel"]

DOPANT_COMBOS = [
    ("La", "Ca"), ("Ca", "Mn"), ("Mn", "Ni"), ("La", "Ni"),
    ("La", "Ca", "Mn"), ("Ca", "Mn", "Ni"), ("La", "Ca", "Mn", "Ni"),
]

MAIN_KW_EN = [
    "hydrotalcite", "layered double hydroxides",
    "hydrotalcite catalyst", "LDH catalyst",
    "hydrotalcite NOx", "hydrotalcite SCR",
    "La hydrotalcite", "Ca hydrotalcite", "Mn hydrotalcite", "Ni hydrotalcite",
    "La doped hydrotalcite", "Ca doped hydrotalcite",
    "Mn doped hydrotalcite", "Ni doped hydrotalcite",
]

CATALYSIS_KW = [
    "catalyst", "catalysis", "catalytic", "oxidation", "reduction",
    "denitrification", "NO2", "nitrogen oxides", "NOx", "combustion",
    "exhaust gas", "emission control", "SCR", "selective catalytic reduction",
    "deNOx", "NOx removal", "NOx reduction",
]  # se quitaron "NO" y "K" por falsos positivos

EXPERIMENT_KW = [
    "temperature", "°C", "pH", "solution", "precursor", "reactant",
    "feed gas", "reaction conditions", "flow rate",
    "conversion", "selectivity", "yield",
]