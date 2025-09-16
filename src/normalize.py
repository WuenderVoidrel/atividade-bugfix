from typing import List, Dict
from dateutil import parser as dateparser

def _parse_date_any(it: Dict):
    # tenta published, depois updated
    for key in ("published","updated"):
        s = it.get(key, "")
        if s:
            try: return dateparser.parse(s)
            except Exception: pass
    return None

def normalize(items: List[Dict]) -> List[Dict]:
    out = []
    for it in items:
        out.append({ **it, "published_dt": _parse_date_any(it) })
    return out

def dedupe(items: List[Dict]) -> List[Dict]:
    seen = set(); out = []
    for it in items:
        key = (it.get("title","").lower().strip(), it.get("link","").lower().strip())
        if key in seen: continue
        seen.add(key); out.append(it)
    return out
# TEST: entradas com mesmo titulo mas links diferentes devem permanecer
