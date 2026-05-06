import json
from pathlib import Path
from difflib import get_close_matches
import re

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "CORPUSExtractStationCRS.json"

with open(DATA_PATH, "r", encoding="utf-8") as f:
    stations = json.load(f)



def normalise(text):
    if not text: 
        return set()
    cleaned = re.sub(r"[^a-z0-9]"," ",text.lower())
    return set(cleaned.split())

def get_crs(name):
    # Testing 
    print(type(stations))
    print(list (stations.keys())[:5])
    print(type(stations["TIPLOCDATA"]))
    print(list(stations["TIPLOCDATA"])[:3])

    if not name: return None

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

    input_tokens = normalise(name)

    best_match = None
    best_score = 0
    

    
    # matching similarity
    for s in station_items:
        station_name = s["NLCDESC"]

        if not station_name:
            continue

        station_tokens = normalise(station_name)

        if not input_tokens or not station_tokens:
            continue

        overlap = len(input_tokens & station_tokens)
        score = overlap / len(station_tokens)

        if score > best_score:
            best_score = score
            best_match = s

    if best_score >= 0.5:
        return best_match["3ALPHA"].strip()

    station_names = [s["NLCDESC"] for s in station_items]    
    
    match = get_close_matches(name, station_names, n=1, cutoff=0.85)

    if not match:
        return None
    

    # Find station CRS
    for s in station_items:
        if s["NLCDESC"] == match[0]:
            return s["3ALPHA"].strip()
    
    return None
