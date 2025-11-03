from rapidfuzz import fuzz, process
from typing import List, Dict

def aliasify(term: str, aliases: Dict[str, List[str]]) -> List[str]:
    for k, vs in aliases.items():
        if term.lower() == k.lower() or term.lower() in [v.lower() for v in vs]:
            return k
    return term

def coverage(required: List[str], have: List[str], aliases: Dict[str, List[str]]):
    norm_have = {aliasify(h, aliases).lower() for h in have}
    hits, misses = [], []
    for r in required:
        r_norm = aliasify(r, aliases).lower()
        best = max([fuzz.token_set_ratio(r_norm, h) for h in norm_have] or [0])
        if best >= 80:
            hits.append(r)
        else:
            misses.append(r)
    return hits, misses

def score(job: dict, profile: dict) -> dict:
    required = job.get("requirements", [])
    nice = job.get("nice_to_haves", [])
    have = profile.get("core", []) + profile.get("nice_to_have", [])
    aliases = profile.get("aliases", {})


    hits, misses = coverage(required, have, aliases)
    skill_match = len(hits) / max(1, len(required))
    # hard penalty for critical misses
    if any(m for m in misses if m.lower() in {"c#", ".net", "asp.net core"}):
        skill_match *= 0.8

    seniority = 1.0 if any(k in job["description"].lower() for k in ["senior", "lead", "architect"]) else 0.5
    cloud_parity = 1.0 if ("azure" in job["description"].lower() or "aws" in job["description"].lower()) else 0.3
    location_fit = 1.0 if any(k in (job.get("location") or "").lower() for k in ["remote", "atlanta", "ga", "georgia"]) else 0.4
    domain_fit = 0.8 if any(k in job["description"].lower() for k in ["manufacturing", "erp", "supply chain"]) else 0.5


    red_penalty = 0.0
    if any(k in job["description"].lower() for k in ["react", "angular"]) and "backend" not in job["description"].lower():
        red_penalty += 0.2
    if "relocation" in job["description"].lower():
        red_penalty += 0.1
    overall = 0.45*skill_match + 0.15*seniority + 0.10*cloud_parity + 0.10*location_fit + 0.10*domain_fit + 0.10*(1-red_penalty)
    explanation = {
    "hits": hits,
    "misses": misses,
    "notes": [
            f"seniority={'yes' if seniority>0.5 else 'maybe'}",
            f"cloud={'ok' if cloud_parity>0.5 else 'weak'}",
            f"location={'ok' if location_fit>0.5 else 'weak'}",
            f"domain={'ok' if domain_fit>0.5 else 'generic'}",
            f"red_penalty={red_penalty}",
        ]
    }
    return {"score": round(overall, 3), "explanation": explanation}