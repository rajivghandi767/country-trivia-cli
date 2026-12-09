from __future__ import annotations

import csv
from pathlib import Path

CountryCapital = tuple[str, str]

DEFAULT_CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "country_capitals.csv"


def load_country_capital_data(csv_path: Path = DEFAULT_CSV_PATH) -> list[CountryCapital]:
    """Load `(country, capital)` pairs from the bundled CSV dataset using stdlib only."""
    pairs: list[CountryCapital] = []
    with csv_path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            country = (row.get("Country") or "").strip()
            capital = (row.get("Capital") or "").strip()
            if country and capital:
                pairs.append((country, capital))
    return pairs
