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

# Create Common stopwords
def build_stopwords(station_items, threshold=0.15):
    counter = Counter()

    total = len(station_items)

    for s in station_items:
        name = s.get("NLCDESC", "")
        words = set(name.lower().split())
        counter.update(words)

    stopwords = [
        word for word, count in counter.items()
        if count / total > threshold
    ]

    return stopwords

# Build stopwords
stopwords = set(build_stopwords(station_items))

# Normalization
def normalise(text, stopwords = None):
    if not text: 
        return set()
    cleaned = re.sub(r"[^a-z0-9\s]"," ",text.lower())
    tokens = set(cleaned.split())

    if stopwords:
        tokens = tokens - stopwords
    return tokens

# Matching CRS
def get_crs(name):

    if not name: return None
    
    input_tokens = normalise(name, stopwords)

    best_match = None
    best_score = 0

    for s in station_items:
        station_name = s["NLCDESC"]

        if not station_name:
            continue

        station_tokens = normalise(station_name, stopwords)

        if not station_tokens or not input_tokens:
            continue
        
        overlap = input_tokens & station_tokens

        score = len(overlap) / max(len(station_tokens), 1)

        if station_name.strip().lower() == name.strip().lower():
            score += 1.5

        if score > best_score:
            best_score = score
            best_match = s

    if best_match and best_score >= 0.5:
        return best_match["3ALPHA"].strip()
        
    return None
