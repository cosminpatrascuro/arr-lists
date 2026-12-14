# Instrucțiuni pentru Claude

Acest repo conține liste de filme și seriale citite de **Radarr** și **Sonarr** prin
URL-ul raw de pe GitHub. Orice greșeală de ID duce la descărcarea titlului greșit,
așa că ID-urile corecte sunt cel mai important lucru.

## Structură

- `movies/<nume>.json` → liste pentru Radarr (Import List „Custom List”)
- `tv/<nume>.json` → liste pentru Sonarr (Import List „Custom List”)
- `scripts/validate.py` → validator; rulează-l după fiecare modificare

Numele fișierelor: litere mici, cifre și cratimă (`craciun-2026.json`). O listă nouă
= un fișier nou; spune-i utilizatorului că trebuie adăugată și în Radarr/Sonarr
(vezi README).

## Format

Filme (`movies/*.json`) — `id` este **ID-ul TMDB** (singurul câmp citit de Radarr):

```json
[
  { "title": "The Matrix", "year": 1999, "id": 603, "imdb_id": "tt0133093" }
]
```

Seriale (`tv/*.json`) — `tvdbId` este **ID-ul TheTVDB** (obligatoriu):

```json
[
  { "title": "Breaking Bad", "year": 2008, "tvdbId": 81189, "tmdbId": 1396, "imdbId": "tt0903747" }
]
```

Câmpuri permise: filme `id, title, year, imdb_id, note`; seriale
`tvdbId, tmdbId, imdbId, title, year, note`. `note` e text liber (ex. „recomandat de Ana”).
Indentare 2 spații, lista sortată alfabetic după `title` (`python3 scripts/validate.py --fix`
face asta automat).

## Reguli

1. **Nu ghici niciodată un ID.** Caută-l pe themoviedb.org (filme, `tmdbId`),
   thetvdb.com (seriale, `tvdbId`) sau imdb.com și verifică titlul + anul. Dacă nu poți
   verifica, spune-o și cere confirmare în loc să scrii un ID din memorie.
2. Dacă un titlu e ambiguu (remake-uri, același nume, film vs. serial), întreabă care
   versiune înainte să-l adaugi.
3. Nu adăuga duplicate; dacă titlul există deja în listă, spune-i utilizatorului.
4. A scoate un titlu din listă **nu** îl șterge din Radarr/Sonarr (depinde de setarea
   „Clean Library Level” a utilizatorului) — menționează asta când ștergi ceva.
5. Rulează `python3 scripts/validate.py --fix` înainte de commit; trebuie să treacă.
6. Mesaje de commit scurte, în română: `filme/watchlist: + Dune: Part Two (2024)`,
   `seriale/watchlist: − Lost`.
