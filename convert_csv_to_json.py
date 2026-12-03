#!/usr/bin/env python3
"""Convert the Film Finder semicolon-separated CSV into the local films.json file."""

import csv
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import quote

CSV_FILE = Path("film_database.csv")
JSON_FILE = Path("films.json")


def clean(value):
    return (value or "").strip()


def slugify(value):
    value = unicodedata.normalize("NFKD", value)
    value = "".join(char for char in value if not unicodedata.combining(char))
    value = value.lower().replace("&", " and ")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value or "film"


def main():
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Put {CSV_FILE.name} beside this script.")

    films = []
    used_ids = set()
    slug_counts = {}

    with CSV_FILE.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=";")

        required = {"Name", "Ava", "DX extract", "DX full"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"CSV is missing columns: {', '.join(sorted(missing))}")

        for row in reader:
            name = clean(row.get("Name"))
            base = slugify(name)
            slug_counts[base] = slug_counts.get(base, 0) + 1
            number = slug_counts[base]
            film_id = base if number == 1 else f"{base}-{number}"

            while film_id in used_ids:
                number += 1
                film_id = f"{base}-{number}"
            used_ids.add(film_id)

            try:
                availability = int(clean(row.get("Ava")))
            except ValueError:
                availability = 1

            try:
                reliability = int(clean(row.get("reliability")))
            except ValueError:
                reliability = 0

            picture_name = clean(row.get("Pic"))
            picture = f"images/{quote(picture_name, safe='-_.()')}" if picture_name else ""

            films.append({
                "url_name": film_id,
                "name": name,
                "og_film_or_information": clean(row.get("Original Film or informations")),
                "manufacturer": clean(row.get("Manufacturer")),
                "reliability": reliability,
                "country": clean(row.get("Country")),
                "begin_year": clean(row.get("Beginning year")),
                "end_year": clean(row.get("End year")),
                "distributor": clean(row.get("Distributor")),
                "availability": availability,
                "dx_extract": clean(row.get("DX extract")),
                "dx_full": clean(row.get("DX full")),
                "picture": picture
            })

    JSON_FILE.write_text(
        json.dumps(films, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8"
    )
    print(f"Converted {len(films)} records to {JSON_FILE}")


if __name__ == "__main__":
    main()
