from typing import List, Dict
from dateutil import parser as dateparser

def _parse_date(s: str):
    if not s: return None
    try: return dateparser.parse(s)
    except Exception: return None

def normalize(items: List[Dict]) -> List[Dict]:
    out = []
    for it in items:
        out.append({ **it, "published_dt": _parse_date(it.get("published","")) })
    return out

def dedupe(items: List[Dict]) -> List[Dict]:
    seen = set()
    out = []
    for it in items:
        key = (it.get("title","").lower().strip(), it.get("link","").lower().strip())
        if key in seen: continue
        seen.add(key); out.append(it)
    return out
