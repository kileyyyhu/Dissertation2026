import json
import re
from pathlib import Path
from difflib import get_close_matches
from collections import Counter

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "CORPUSExtractStationCRS.json"

with open(DATA_PATH, "r", encoding="utf-8") as f:
    stations = json.load(f)

# dataset is inside TIPLOCDATA
    # sample CRS data format
    # NLCDESC - Readable station name
    # 3ALPHA - CRS three-letter-code for station name

station_list  = stations.get("TIPLOCDATA", [])

station_items = [
    s for s in station_list
    if isinstance(s,dict)
    and s.get("NLCDESC")
    and s.get("3ALPHA")
    and len(s.get("3ALPHA").strip()) == 3

]

def search_stations(query, limit=10):
    
    if not query:
        return []
    
    query = query.lower().strip()

    query_tokens = normalise(query)

    results = []

    for s in station_items:
        name = s["NLCDESC"]

        if not name:
            continue

        name_l = name.lower()

        tokens = normalise(name_l)

        overlap = query_tokens & tokens

        if not overlap and query not in name_l:
            continue

        base_score = 0

        if query == name_l:
            base_score += 100

        elif query in name_l:
            base_score += 20

        if name_l.startswith(query):
            base_score += 10
        
        base_score += len(overlap) * 5

        base_score -= len(tokens) * 0.5

        if " lt" in name_l:
            base_score -= 50

        results.append((base_score, {
            "name": name,
            "crs": s["3ALPHA"]
        }))

    
    results.sort(
        key=lambda x:(
            -x[0],
            len(x[1]["name"])
            )
    )

    print("SEARCH RESULTS:", results[:5])

        
    return [r[1] for r in results[:limit]]

# Normalization
def normalise(text, stopwords = None):
    if not text: return set()
    cleaned = re.sub(r"[^a-z0-9\s]"," ",text.lower())
    tokens = set(cleaned.split())
    return tokens

# Matching CRS
def get_crs(name):

    if not name: return None
    
    name= name.lower().strip()

    for s in station_items:
        if s["NLCDESC"] and s["NLCDESC"].lower() == name:
            return s["3ALPHA"].strip()
    
    results = search_stations(name, limit=1)

    if results:
        return results[0]["crs"]
    
    
    return None
