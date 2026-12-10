"""Build cockpit/index.html: inject the JSON datasets from ../data into template.html.

By default the figures are randomised (see anonymize.py) because the Vercel site is public.
Use `python cockpit/export.py --real` for a private copy with the real figures.
"""
import json
import sys
from pathlib import Path

from anonymize import anonymize

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"

DATASETS = {
    "poids": "poids_top5000.json",
    "kpis": "kpis_leviers.json",
    "territoires": "territoires.json",
    "topics": "topics_top_vs_all.json",
    "mensuel": "clics_mensuels.json",
    "souscat": "sous_categories.json",
    "kwdiff": "keywords_click_diff.json",
}

real = "--real" in sys.argv
payload = {k: json.loads((DATA / f).read_text(encoding="utf-8")) for k, f in DATASETS.items()}
if not real:
    payload = anonymize(payload)

blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", blob, 1)
if not real:
    note = '<p class="gc-sample">Illustrative figures: all values on this page are randomised.</p>'
    html = html.replace("</h1>", "</h1>\n    " + note, 1)
    html = html.replace("</style>", ".gc .gc-sample { margin: 6px 0 0; font-size: 13px; color: #4d557f; font-style: italic; }\n</style>", 1)
out = HERE / ("index-real.html" if real else "index.html")
out.write_text(html, encoding="utf-8")
print("wrote", out, "(real figures)" if real else "(randomised figures)")
