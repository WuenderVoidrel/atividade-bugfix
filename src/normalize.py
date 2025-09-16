from typing import List, Dict
from dateutil import parser as dateparser

def _parse_date_any(it: Dict):
    for key in ("published","updated"):
        s = it.get(key, "")
        if s:
            try: return dateparser.parse(s)
            except Exception: pass
    return None

def normalize(items: List[Dict]) -> List[Dict]:
    return [{ **it, "published_dt": _parse_date_any(it) } for it in items]

def dedupe(items: List[Dict]) -> List[Dict]:
    seen = set(); out = []
    for it in items:
        title = (it.get("title","") or "").lower().strip()
        link  = (it.get("link","") or "").lower().strip()
        key = (title, link)
        if key in seen: 
            continue
        seen.add(key); out.append(it)
    return out
