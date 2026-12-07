"""Build cockpit/index.html: inject the JSON datasets from ../data into template.html."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"

DATASETS = {
    "poids": "poids_top5000.json",
    "kpis": "kpis_leviers.json",
    "territoires": "territoires.json",
    "topics": "topics_top_vs_all.json",
    "mensuel": "clics_mensuels.json",
    "souscat": "sous_categories.json",
}

payload = {k: json.loads((DATA / f).read_text(encoding="utf-8")) for k, f in DATASETS.items()}
blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", blob, 1)
(HERE / "index.html").write_text(html, encoding="utf-8")
print("wrote", HERE / "index.html")
