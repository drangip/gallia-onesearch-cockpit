"""Randomise the cockpit datasets for public sharing.

Every volume gets a global scale factor plus per-value noise, shares are perturbed,
and totals, ratios and changes are recomputed so the page stays internally consistent.
Names (territories, topics, sub-categories) are kept.
"""
import random


def anonymize(data, seed=None):
    rnd = random.Random(seed)
    g = rnd.uniform(0.55, 1.45)  # hides the overall order of magnitude

    def vol(v, spread=0.3):
        if v is None:
            return None
        return int(round(v * g * rnd.uniform(1 - spread, 1 + spread)))

    def share(s, lo=0.002, hi=0.95):
        return min(hi, max(lo, s * rnd.uniform(0.7, 1.3)))

    def var(lo=-35, hi=35):
        return round(rnd.uniform(lo, hi), 1)

    out = {}

    # Territories
    terr = []
    for r in data["territoires"]:
        n = dict(r)
        n["mots_cles"] = int(round(r["mots_cles"] * rnd.uniform(0.7, 1.3)))
        n["searches"] = vol(r["searches"])
        n["impr_seo"], n["impr_sea"] = vol(r["impr_seo"]), vol(r["impr_sea"])
        n["clics_seo"], n["clics_sea"] = vol(r["clics_seo"]), vol(r["clics_sea"])
        n["impressions"] = n["impr_seo"] + n["impr_sea"]
        n["clics"] = n["clics_seo"] + n["clics_sea"]
        for k in ("searches_var", "clics_var", "clics_sea_var", "clics_seo_var"):
            n[k] = var()
        n["coverage_var_pts"] = var(-2, 2)
        n["impr_coverage_var_pts"] = var(-40, 40)
        terr.append(n)
    out["territoires"] = terr

    # Channel KPIs: SEO and SEA drawn, One Search derived
    k = {r["levier"]: dict(r) for r in data["kpis"]}
    searches = vol(k["One Search"]["searches"])
    for lev in ("SEO", "SEA"):
        r = k[lev]
        r["impressions"], r["clics"], r["euros"] = vol(r["impressions"]), vol(r["clics"]), round(r["euros"] * g * rnd.uniform(0.7, 1.3), 2)
    o, seo, sea = k["One Search"], k["SEO"], k["SEA"]
    o["impressions"] = seo["impressions"] + sea["impressions"]
    o["clics"] = seo["clics"] + sea["clics"]
    o["euros"] = round(sea["euros"] / sea["clics"], 2) if sea["clics"] else 0
    sv = var(-20, 20)
    for r in k.values():
        r["searches"] = searches
        r["searches_var"] = sv
        r["ctr"] = round(r["clics"] / r["impressions"] * 100, 2) if r["impressions"] else 0
        r["coverage"] = round(r["clics"] / searches * 100, 2)
        for f in ("impressions_var", "clics_var", "ctr_var", "euros_var", "impr_coverage_var"):
            r[f] = var()
        r["coverage_var_pts"] = var(-1, 1)
    out["kpis"] = [k[r["levier"]] for r in data["kpis"]]

    # Weight of priority keywords
    # priority values match the KPI cards; All = priority / perturbed share
    linked = {
        "Searches": searches, "Searches (excl. unclassified)": searches,
        "Impressions": o["impressions"], "Clicks": o["clics"],
        "SEO clicks": seo["clics"], "SEA clicks": sea["clics"],
        "SEA cost (€)": sea["euros"], "SEO value (€)": seo["euros"],
    }
    poids = []
    for r in data["poids"]:
        n = dict(r, note="")
        s = share(r["priority"] / r["all"])
        if r["indicator"] in linked:
            n["priority"] = linked[r["indicator"]]
            n["all"] = n["priority"] / s
        else:
            n["all"] = vol(r["all"])
            n["priority"] = n["all"] * s
        dec = 2 if "€" in r["indicator"] else 0
        n["priority"], n["all"] = round(n["priority"], dec), round(n["all"], dec)
        if dec == 0:
            n["priority"], n["all"] = int(n["priority"]), int(n["all"])
        poids.append(n)
    out["poids"] = poids

    # Topics: priority vs All
    topics = []
    for r in data["topics"]:
        n = dict(r)
        n["searches_all"], n["clics_all"] = vol(r["searches_all"]), vol(r["clics_all"])
        n["searches_top5000"] = int(round(n["searches_all"] * share(r["searches_top5000"] / r["searches_all"], 0, 0.95))) if r["searches_all"] else 0
        n["clics_top5000"] = int(round(n["clics_all"] * share(r["clics_top5000"] / r["clics_all"], 0, 0.95))) if r["clics_all"] else 0
        topics.append(n)
    out["topics"] = topics

    # Monthly clicks: priority rows drawn, All rows derived from a perturbed share
    men = []
    top = {r["mois"]: r for r in data["mensuel"] if r["perimetre"] == "Top 5000"}
    alls = {r["mois"]: r for r in data["mensuel"] if r["perimetre"] == "All"}
    for m, r in top.items():
        t = dict(r, clics_seo=vol(r["clics_seo"]), clics_sea=vol(r["clics_sea"]))
        t["clics"] = t["clics_seo"] + t["clics_sea"]
        men.append(t)
        if m in alls:
            a = alls[m]
            s_seo = share(r["clics_seo"] / a["clics_seo"]) if a["clics_seo"] else 1
            s_sea = share(r["clics_sea"] / a["clics_sea"]) if a["clics_sea"] else 1
            n = dict(a, clics_seo=int(round(t["clics_seo"] / s_seo)), clics_sea=int(round(t["clics_sea"] / s_sea)))
            n["clics"] = n["clics_seo"] + n["clics_sea"]
            men.append(n)
    out["mensuel"] = men

    # Sub-categories
    sc = []
    for r in data["souscat"]:
        n = dict(r)
        n["searches"] = vol(r["searches"])
        n["impr_seo"], n["impr_sea"] = vol(r["impr_seo"]), vol(r["impr_sea"])
        n["impressions"] = n["impr_seo"] + n["impr_sea"]
        if r.get("clics") is not None:
            n["clics_seo"], n["clics_sea"] = vol(r["clics_seo"]), vol(r["clics_sea"])
            n["clics"] = n["clics_seo"] + n["clics_sea"]
        sc.append(n)
    out["souscat"] = sc

    # Click differential keywords (already illustrative): rescale volumes and cost
    kw = []
    for r in data.get("kwdiff", []):
        n = dict(r, seo_clicks=vol(r["seo_clicks"]), sea_clicks=vol(r["sea_clicks"]))
        n["sea_cost"] = round(r["sea_cost"] / max(1, r["sea_clicks"]) * n["sea_clicks"] * rnd.uniform(0.8, 1.2), 2)
        kw.append(n)
    out["kwdiff"] = kw
    return out
