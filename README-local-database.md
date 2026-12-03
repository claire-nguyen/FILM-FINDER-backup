# Film Finder — local JSON database version

## What changed

- Film search now reads `films.json` generated from the supplied `film_database.csv`.
- Search by film name, manufacturer, 4-digit DX extract, 6-digit DX full code, or DX number (for example `87-7`) is handled in the browser. Manufacturer search also checks film names because many CSV rows have an empty Manufacturer cell.
- Availability and film-type filters remain in place.
- Film detail pages look up records from the local JSON file.
- Daily Mystery Roll selects from all locally stored records marked available (Ava = 2 or 3), excludes IDs already stored in `localStorage`, and still uses the weather-based ISO preference.
- Sample Photos now reads local image paths from `sample-photos.json`; it no longer requests photos from Google or Wikimedia.
- The CSV `Pic` column is mapped to `images/<filename>` for film-package images, where those image assets are present.

## Files to use

Copy these files into the same folder as your existing website:

- `filmfinder.js` (replace the old file)
- `films.json` (new)
- `sample-photos.json` (new)

The supplied `index.html`, `results.html`, and `style.css` are included unchanged as reference copies. You do not need to replace them if yours are already the same.

Keep your existing logo assets and any other image folders. If you have film-package images named in the CSV `Pic` column, put them in an `images/` folder beside `index.html`.

## Add your own local Sample Photos

1. Create a folder such as `sample-photos/kodak-gold-200/`.
2. Put image files inside it, for example `01.jpg`, `02.jpg`, `03.jpg`.
3. Open `sample-photos.json`.
4. Add the file paths under the film's ID (the ID is shown in the URL after `?film=`).

Example:

```json
{
  "kodak-portra-400-new": [
    "sample-photos/kodak-portra-400-new/01.jpg",
    "sample-photos/kodak-portra-400-new/02.jpg"
  ],
  "kodak-gold-200": [
    "sample-photos/kodak-gold-200/01.jpg"
  ]
}
```

The IDs in this example are generated from film names. Duplicate names get suffixes such as `-2`, `-3`.

## Run locally

Use VS Code Live Server or another local HTTP server. Do not open `index.html` directly with a `file://` URL, because browsers normally block `fetch()` to local JSON files from file URLs.

## Deploy to GitHub Pages

Commit and push `filmfinder.js`, `films.json`, and `sample-photos.json` together with the rest of the site. Keep the JSON files in the same directory as `index.html` and `results.html`. GitHub Pages is case-sensitive, so filenames must match exactly.

## What still needs an internet connection

The film database and Sample Photos are local. The weather widget still calls Open-Meteo, uses the browser Geolocation API when permission is available, and loads weather icons from OpenWeather. If location permission is blocked, the code falls back to Toronto coordinates. Therefore, the complete site is not fully offline, but film search, filtering, detail data, and local photos do not need the external film database or image-search APIs.

## CSV format and mapping

The supplied CSV is semicolon-separated (`;`) and contains 8,710 rows. In the supplied snapshot, 425 records are marked on the market (Ava = 2 or 3), 750 are unknown (Ava = 1), and 7,535 are discontinued (Ava = 0). The converter maps:

- `DX extract` → `dx_extract`
- `DX full` → `dx_full`
- `Name` → `name`
- `Original Film or informations` → `og_film_or_information`
- `Manufacturer` → `manufacturer`
- `reliability` → `reliability`
- `Country` → `country`
- `Beginning year` → `begin_year`
- `End year` → `end_year`
- `Distributor` → `distributor`
- `Ava` → `availability`
- `Pic` → `picture`

Availability values retain the dataset's meaning: `0` discontinued, `1` unknown, `2` or `3` on the market.

## Regenerate JSON after updating the CSV

Put `film_database.csv` beside `convert_csv_to_json.py`, then run:

```bash
python convert_csv_to_json.py
```
