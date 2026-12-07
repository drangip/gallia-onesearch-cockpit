# Gallia OneSearch cockpit (mock-up)

SEO + SEA cockpit for Laboratoire Gallia, Q3 2026, rebuilt from the Looker Studio "OneSearch" report (scope: priority keywords, top ~5,000 queries).

- `data/build.py` builds the JSON datasets from the figures read in the Looker PDF exports.
- `cockpit/template.html` is the page; `cockpit/export.py` injects the datasets and writes `cockpit/index.html`.
- `logo/` holds the Gallia and WPP Media logos.

Rebuild:

```
python data/build.py
python cockpit/export.py
```

Open `cockpit/index.html` in a browser (needs network access for d3 from jsDelivr).

Filters are mock-ups and are not yet connected to the figures.
