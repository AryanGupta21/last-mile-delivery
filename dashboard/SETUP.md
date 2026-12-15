# Setup: run the dashboard from a fresh clone

The dashboard is a static website (plain HTML, CSS and JavaScript). There is **no build step and no npm install** needed to view it.
Chart.js and Leaflet are already committed in `dashboard/public/vendor/`.

## 1. Get the code

```powershell
git clone https://github.com/AryanGupta21/last-mile-delivery.git
cd last-mile-delivery
git checkout dashboard
```
The repo is private: you need access from the owner. The dashboard lives on the `dashboard` branch until it is merged.
Do not publish it publicly without the owner's permission (no licence file).

## 2. Requirements

- Python 3.8+ (`python3 --version`; on Windows `python` or `py` may work instead of `python3`)
- A web browser. Internet is only needed for the map tiles (OpenStreetMap); everything else works offline.

## 3. Start it

```powershell
python3 dashboard/serve.py
```
It prints `http://localhost:8000/` and opens your browser. Ctrl+click the link if it does not open. Stop with Ctrl+C.
Another port: `python3 dashboard/serve.py 8080`.

Plain alternative (no link is printed, open the address yourself):
```powershell
cd dashboard/public
python3 -m http.server 8000
```
then browse to http://localhost:8000. Opening `index.html` by double-click will not work (browsers block loading the JSON files from `file://`).

## 4. Optional: rebuild the data

The JSON in `dashboard/public/data/` is already committed. Rebuild only if you change `data/secondary/*.csv` or `dashboard/data_supplement/*.csv`:
```powershell
python3 -I dashboard/build_data.py
```
Never run `scripts/collection/phase1.py` or other download scripts for this.

## 5. Optional: run the tests

```powershell
python3 -I dashboard/tests/test_data.py
node --test dashboard/tests/calc.test.mjs dashboard/tests/sim.test.mjs
```
Node 18+ is needed for the JavaScript tests. The browser test (`dashboard/tests/qa.mjs`) also needs Playwright with Chromium:
```powershell
npm install playwright
npx playwright install chromium
$env:PW_DIR = (Get-Location).Path
python3 dashboard/serve.py 8765   # in another terminal
node dashboard/tests/qa.mjs
```
Screenshots are written to `dashboard/qa/`.

## Troubleshooting

- Blank page or "Loading data...": you opened the file directly or the server is not running. Use step 3.
- `python3` not found on Windows: try `python dashboard/serve.py` or `py dashboard/serve.py`.
- Port in use: pass another port number.
- Map shows grey squares: no internet for OpenStreetMap tiles; the markers still show.
