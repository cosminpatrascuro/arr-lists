#!/usr/bin/env python3
"""Validează listele din movies/ (Radarr) și tv/ (Sonarr).

Rulare:  python3 scripts/validate.py          # doar verifică
         python3 scripts/validate.py --fix    # sortează și reformatează fișierele

Reguli:
  movies/*.json  -> array de obiecte; obligatoriu "id" (TMDB, int > 0) și "title"
  tv/*.json      -> array de obiecte; obligatoriu "tvdbId" (int > 0) și "title"
  Fără duplicate (după ID) în același fișier. Opțional: "year", "imdb_id"/"imdbId",
  "tmdbId" (doar seriale), "note".
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMDB_RE = re.compile(r"^tt\d{7,9}$")

SCHEMAS = {
    "movies": {
        "id_key": "id",
        "allowed": {"id", "title", "year", "imdb_id", "note"},
        "imdb_key": "imdb_id",
    },
    "tv": {
        "id_key": "tvdbId",
        "allowed": {"tvdbId", "tmdbId", "imdbId", "title", "year", "note"},
        "imdb_key": "imdbId",
    },
}


def is_pos_int(v):
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def check_file(path: Path, schema: dict, fix: bool) -> list[str]:
    errors = []
    rel = path.relative_to(ROOT)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"{rel}: JSON invalid: {e}"]
    if not isinstance(data, list):
        return [f"{rel}: trebuie să fie un array JSON ([...])"]

    id_key = schema["id_key"]
    seen = {}
    for i, item in enumerate(data):
        where = f"{rel}[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{where}: fiecare intrare trebuie să fie un obiect")
            continue
        label = item.get("title", "?")
        if not is_pos_int(item.get(id_key)):
            errors.append(f"{where} ({label}): '{id_key}' lipsește sau nu e întreg pozitiv")
        if not isinstance(item.get("title"), str) or not item["title"].strip():
            errors.append(f"{where}: 'title' lipsește")
        extra = set(item) - schema["allowed"]
        if extra:
            errors.append(f"{where} ({label}): câmpuri necunoscute {sorted(extra)}")
        if "year" in item and not (is_pos_int(item["year"]) and 1870 <= item["year"] <= 2100):
            errors.append(f"{where} ({label}): 'year' invalid")
        imdb = item.get(schema["imdb_key"])
        if imdb is not None and not (isinstance(imdb, str) and IMDB_RE.match(imdb)):
            errors.append(f"{where} ({label}): '{schema['imdb_key']}' trebuie să arate ca tt1234567")
        if "tmdbId" in item and not is_pos_int(item["tmdbId"]):
            errors.append(f"{where} ({label}): 'tmdbId' invalid")
        key = item.get(id_key)
        if key in seen:
            errors.append(f"{where} ({label}): duplicat cu intrarea [{seen[key]}] ({id_key}={key})")
        else:
            seen[key] = i

    if fix and not errors:
        data.sort(key=lambda x: (x["title"].casefold(), x.get("year", 0)))
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return errors


def main() -> int:
    fix = "--fix" in sys.argv
    errors = []
    count = 0
    for folder, schema in SCHEMAS.items():
        for path in sorted((ROOT / folder).glob("*.json")):
            count += 1
            errors += check_file(path, schema, fix)
    if errors:
        print("\n".join(errors))
        print(f"\n✗ {len(errors)} erori")
        return 1
    print(f"✓ {count} liste valide")
    return 0


if __name__ == "__main__":
    sys.exit(main())
