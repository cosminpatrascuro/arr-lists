# Liste filme & seriale pentru Radarr / Sonarr

Fiecare fișier JSON din `movies/` e o listă pentru **Radarr**, fiecare din `tv/` o listă
pentru **Sonarr**. Le editezi (manual sau cu Claude), faci commit, iar Radarr/Sonarr le
recitesc singure la intervalul de sincronizare al listelor (implicit câteva ore).

## Conectare în Radarr

Settings → Import Lists → **+** → **Custom List**

- **List URL:** `https://raw.githubusercontent.com/cosminpatrascuro/arr-lists/main/movies/watchlist.json`
- Bifează *Enable* și *Enable Automatic Add*, alege Quality Profile și Root Folder
- *Monitor*: „Movie Only”, *Search on Add*: după preferință

## Conectare în Sonarr

Settings → Import Lists → **+** → **Custom List**

- **List URL:** `https://raw.githubusercontent.com/cosminpatrascuro/arr-lists/main/tv/watchlist.json`
- Alege Quality Profile, Root Folder, *Monitor* (ex. „All Episodes” sau „Future Episodes”)

Pentru fiecare fișier nou (ex. `movies/craciun.json`) adaugi încă o listă cu URL-ul lui —
așa poți avea profile/foldere diferite pe liste.

> Repo-ul trebuie să fie **public** ca Radarr/Sonarr să poată citi URL-ul raw fără autentificare.

## Editare cu Claude

Cere-i direct, de ex.: *„adaugă Dune: Part Two și Oppenheimer în lista de filme”* sau
*„scoate Lost din seriale”*. Regulile pe care le urmează Claude (ID-uri verificate,
format, mesaje de commit) sunt în [CLAUDE.md](CLAUDE.md).

## Format

```json
// movies/*.json — "id" = ID TMDB
[{ "title": "The Matrix", "year": 1999, "id": 603, "imdb_id": "tt0133093" }]

// tv/*.json — "tvdbId" = ID TheTVDB
[{ "title": "Breaking Bad", "year": 2008, "tvdbId": 81189, "tmdbId": 1396, "imdbId": "tt0903747" }]
```

Verificare locală: `python3 scripts/validate.py` (`--fix` sortează și reformatează).
La fiecare push, GitHub Actions rulează aceeași validare.
