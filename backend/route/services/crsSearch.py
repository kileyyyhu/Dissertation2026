import json
import re
import pandas as pd
from pathlib import Path
from difflib import get_close_matches
from collections import Counter


# json file
BASE_DIR = Path(__file__).resolve().parents[2]

JSON_PATH = BASE_DIR / "data" / "CORPUSExtractStationCRS.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    stations = json.load(f)

# csv file
CSV_PATH = BASE_DIR / "data" / "NaPTAN_contain_lonlat.csv"

df = pd.read_csv(CSV_PATH)

# Testing print
#print("CRS START")
#print("df LOADED", df.shape)
#print("STOPTYPE")
#print(df["StopType"].value_counts().head(10))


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

# Select only from rail station RSE
rail_df = df[df["StopType"] == "RSE"].copy()

rail_df["clean_name"] = (
    rail_df["CommonName"]
    .fillna("")
    .str.lower()
    .str.replace("rail station", "", regex = False)
    .str.replace(r"\(.*?\)","", regex = True)
    .str.strip()
)

station_by_name = {}
station_by_token = {}

for _, row in rail_df.iterrows():
    name = row["clean_name"]

    if not name:
        continue

    entry = {
        "name": row["CommonName"],
        "lat": row["Latitude"],
        "lon": row["Longitude"],
        "atco": row["ATCOCode"]
    }

    station_by_name[name] = entry

    for token in name.split():
        station_by_token.setdefault(token, []).append(entry)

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



# Get station name back for location lon lat
def normalize_station(name):
    if not name:
        return ""
    
    return (
        name.lower()
        .replace("rail station", "")
        .replace("railway station", "")
        .replace("station", "")
        .strip()
    )

def get_station_name_back(crs):
    if not crs:
        return None
    
    crs = crs.strip().upper()

    for s in station_items:
        if s.get("3ALPHA", "").strip().upper() == crs:
            return s.get("NLCDESC")
        
    return None
    
# Get station location
def get_station_location(name):
    if not name:
        return None
    
    name = normalize_station(name)

    best_match = None

    for key, value in station_by_name.items():
        key_clean = key.lower()

        if name == key_clean:
            return value
        
        if name in key_clean:
            return value
    
    return None
