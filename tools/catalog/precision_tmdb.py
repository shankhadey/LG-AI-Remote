"""Test only: of well-known titles that carry a service ID in Wikidata, how many are really on that service in each country now (per TMDB)."""
import json, random
from compare_tmdb import tm, COUNTRIES
NAMES = {"netflix": ["Netflix"], "disney_movie": ["Disney Plus"], "disney_series": ["Disney Plus"], "apple": ["Apple TV Plus", "Apple TV+", "Apple TV"], "apple_show": ["Apple TV Plus", "Apple TV+", "Apple TV"]}
cat = [json.loads(l) for l in open("catalog.jsonl")]
random.seed(1)
for svc, keys in (("Netflix", ["netflix"]), ("Disney+", ["disney_movie", "disney_series"]), ("Apple TV+", ["apple", "apple_show"])):
    pool = sorted([r for r in cat if r.get("tmdb") and any(r["svc"].get(k) for k in keys) and (r["year"] or 0) >= 2010], key=lambda r: -r["links"])[:600]
    sample = random.sample(pool, 80); hits = {c: 0 for c in COUNTRIES}
    for r in sample:
        kind, tid = r["tmdb"].split("/")
        res = tm(f"{kind}/{tid}/watch/providers").get("results", {})
        for c in COUNTRIES:
            names = {p["provider_name"] for p in res.get(c, {}).get("flatrate", [])}
            if names & set(NAMES[keys[0]]): hits[c] += 1
    print(svc.ljust(10), "  ".join(f"{c} {100*hits[c]/len(sample):3.0f}%" for c in COUNTRIES), flush=True)
