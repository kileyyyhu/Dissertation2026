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
    .str.replace(r"[^a-z0-9\s]", " ", regex = True)
    .str.replace(r"rail station|railway station|station", "", regex = False)
    .str.replace(r"\(.*?\)","", regex = True)
    .str.strip()
)

station_by_token = {}

for _, row in rail_df.iterrows():
    clean_name = row["clean_name"]

    if not clean_name:
        continue

    entry = {
        "name": row["CommonName"],
        "lat": row["Latitude"],
        "lon": row["Longitude"],
        "atco": row["ATCOCode"]
    }

    tokens = clean_name.split()

    for token in tokens:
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
def normalise(text):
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

#
input_to_crs = {}

for s in station_items:
    name = normalize_station(s.get("NLCDESC"))
    crs = s.get("3ALPHA")

    if name and crs:
        tokens = frozenset(name.split())
        input_to_crs[name] = crs.strip().upper()

crs_to_station_name = {}

for _, row in rail_df.iterrows():
    common_name = normalize_station(row["CommonName"])

    crs = input_to_crs.get(common_name)

    if not crs:
        continue
        
    crs_to_station_name[crs] = {
        "crs": crs,
        "name": row["CommonName"],
        "lat": row["Latitude"],
        "lon": row["Longitude"],
        "atco": row["ATCOCode"]
    }




    
def get_station_by_crs(crs):
    if not crs:
        return None
    
    return crs_to_station_name.get(crs.strip().upper())


def get_station_location_by_crs(crs):
    if not crs:
        return None
    
    station = crs_to_station_name.get(crs.strip().upper())

    if not station:
        return None
    
    print("TEST this is Location lat & lon: ", "Station name: ", station["name"], station["lat"], station["lon"])
    return {
        "crs": crs,
        "name": station["name"],
        "lat": station["lat"],
        "lon": station["lon"],
    }

#def get_station_name_back(crs):
#    if not crs:
#        return None
    
#    crs = crs.strip().upper()

#   for s in station_items:
#        if s.get("3ALPHA", "").strip().upper() == crs:
#            print("GET STATION BACK: ", s.get("NLCDESC"))
#            return s.get("NLCDESC")
    
#    return None
    
# Get station location
#def get_station_location(name):
#    if not name:
#        return None
    
#    name = normalize_station(name)

#    best_match = None

#   for key, value in station_by_name.items():
#        key_clean = key.lower()

#        if name == key_clean:
#            return value
        
#        if name in key_clean:
#            return value
    
#    return None
