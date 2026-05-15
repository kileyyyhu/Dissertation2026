import json
import re
import pandas as pd
from pathlib import Path
from urllib.parse import unquote

# json file
BASE_DIR = Path(__file__).resolve().parents[2]

JSON_PATH = BASE_DIR / "data" / "CORPUSExtractStationCRS.json"

with open(JSON_PATH, "r", encoding="utf-8") as f:
    stations = json.load(f)

# csv file
CSV_PATH = BASE_DIR / "data" / "NaPTAN_contain_lonlat.csv"

df = None

def load_csv():
    global df

    if df is None:
        df = pd.read_csv(CSV_PATH, low_memory=False)
    return df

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
rail_df = load_csv()
rail_df = rail_df[rail_df["StopType"] == "RSE"].copy()

rail_df["clean_name"] = (
    rail_df["CommonName"]
    .fillna("")
    .str.lower()
    .str.replace(r"[^a-z0-9\s]", " ", regex = True)
    .str.replace(r"rail station|railway station|station", "", regex = False)
    .str.replace(r"\(.*?\)","", regex = True)
    .str.strip()
)

# Get station name back for location lon lat
# Normalize station name
def normalize_station(name):
    if not name:
        return ""
    
    cleaned = (
        str(name)
        .lower()
        .replace("rail station", "")
        .replace("railway station", "")
        .replace("station", "")
    )

    cleaned = re.sub(r"[^a-z0-9\s]", " ", cleaned)

    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    
    return cleaned
    


station_by_token = {}

# Build NaPTAN station list
naptan_station_items = []

for _, row in rail_df.iterrows():
    
    common_name = row["CommonName"]

    if pd.isna(common_name):
        continue
    
    town = row["Town"] if pd.notna(row["Town"]) else ""

    name = f'{common_name} {town}'.strip()

    if not name:
        continue

    normalized = normalize_station(name)

    naptan_station_items.append({
        "name": name,
        "clean": normalized,
        "tokens": set(normalized.split()),
        "lat": row["Latitude"],
        "lon": row["Longitude"],
        "atco": row["ATCOCode"]
    })

# test 
# hardcode to select, issue half solved
priority_high = {"central", "main", "city", "junction"}
priority_low = {"docks", "quay", "harbour", "port"}

# Search CRS from CORPUSE json file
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

        priority_bonus = 0

        for t in tokens:
            if t in priority_high:
                priority_bonus += 15
            if t in priority_low:
                priority_bonus -= 10
                

        if not overlap:
            continue
        
        # Multi-word case
        if len(query_tokens) > 1:
            if not query_tokens.issubset(tokens):
                continue

        if len(query_tokens) == 1:
            if len(overlap) == 0:
                continue
        else:
            if len(overlap) == 0 and query not in name_l:
                continue
        
        base_score = 0

        if query == name_l:
            base_score += 100

        elif query in name_l:
            base_score += 20

        if name_l.startswith(query):
            base_score += 10
        
        base_score += len(overlap) * 5

        if query_tokens == tokens:
            base_score += 100

        elif query_tokens.issubset(tokens):
            base_score += 50

        elif len(query_tokens) > 1:
            base_score += 40

        base_score += priority_bonus

        base_score -= len(tokens) * 0.5

        # hardcode part issues cannot be solved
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

    #print("SEARCH RESULTS:", results[:5])
    # test
    print("FINAL SELECTION RESULTS:", results[:1])
        
    return [r[1] for r in results[:limit]]

# Search lat/lon geographical data for station
def search_latlon_stations(query, limit=5):

    if not query:
        return []
    
    query = normalize_station(query)

    query_tokens = set(query.split())

    results = []

    for s in naptan_station_items:
        overlap = query_tokens & s["tokens"]

        if not overlap and query not in s["clean"]:
            continue
        
        if len(overlap) == 1 and len(query_tokens) > 1:
            continue

        score = 0

        if query == s["clean"]:
            score += 100

        elif query in s["clean"]:
            score += 20

        
        score +=len(overlap) * 5

        score -= len(s["tokens"]) * 0.5

        results.append((score, s))
    
    results.sort(key=lambda x: (-x[0], len(x[1]["name"])))
    
    
    return [r[1] for r in results[:limit]]

# Normalization
def normalise(text):
    if not text: return set()
    cleaned = re.sub(r"[^a-z0-9\s]"," ",text.lower())
    tokens = set(cleaned.split())
    return tokens


# Matching CRS from CORPUSE
def get_crs(name):

    if not name: return None
    
    name= unquote(name)

    name = normalize_station(name)

    for s in station_items:
        if s["NLCDESC"] and s["NLCDESC"].lower() == name:
            return s["3ALPHA"].strip()
    
    results = search_stations(name, limit=1)

    if results:
        return results[0]["crs"]
    
    # test
    print("CRS NOT FOUND FOR THIS STATION:", name)
    
    return None

# Matching Common station name from NaPTAN
def get_csv_station(query):

    results = search_latlon_stations(query, limit =1)

    if not results:
        return None
    
    best = results[0]

    return {
        "name": best["name"],
        "lat": best["lat"],
        "lon": best["lon"],
        "atco": best["atco"]
    }


# str -> set of lowercase token
def tokenize(name):
    return frozenset(
        re.sub(r"[^a-z0-9\s]", " ", name.lower()).split()
    )

# CRS -> tokens
crs_to_tokens = {}

for s in station_items:
    name = s.get("NLCDESC")
    crs = s.get("3ALPHA")

    if not name or not crs:
        continue

    crs_to_tokens[crs.strip().upper()] = normalise(name)

# Normalized station -> CRS
input_to_crs = {}

for s in station_items:
    name = normalize_station(s.get("NLCDESC"))
    
    crs = s.get("3ALPHA")

    if name and crs:
        #tokens = frozenset(name.split())
        input_to_crs[name] = crs.strip().upper()


# CRS -> get lat/lon info
crs_to_station_name = {}

for _, row in rail_df.iterrows():
    common_name = normalize_station(row["CommonName"])

    # exact match    
    crs = input_to_crs.get(common_name)

    best_score = 0

    # closest match
    if not crs:
        common_tokens = set(common_name.split())

        best_crs = None

        for json_name, json_crs in input_to_crs.items():
            json_tokens = set(json_name.split())

            overlap = len(common_tokens & json_tokens)

            score = overlap * 10

            if common_tokens == json_tokens:
                score += 100

            if common_tokens.issubset(json_tokens):
                score += 25

            if json_tokens.issubset(common_tokens):
                score += 25

            # hardcode
            # Not be able to solve WAT multiple waterloo specific issue
            if "east" in json_tokens and "east" not in common_tokens:
                score -= 30

            # hardcode
            # Not be able to solve WAT multiple waterloo specific issue
            if "merseyside" in json_tokens and "merseyside" not in common_tokens:
                score -= 30

            # hardcode
            # Not be able to solve WAT multiple waterloo specific issue
            if "london" in json_tokens:
                score += 20
            if score > best_score:
                best_score = score
                best_crs = json_crs
        
        crs = best_crs
    
    # if not match any
    if not crs:
        continue


    candidate = {
        "crs": crs,
        "name": row["CommonName"],
        "lat": row["Latitude"],
        "lon": row["Longitude"],
        "atco": row["ATCOCode"],
        "score": best_score
    }

    existing = crs_to_station_name.get(crs)

    if (existing is None) or (best_score > existing.get("score", -1)):

        crs_to_station_name[crs] = candidate



        



    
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
    
    result = station.copy()
    result.pop("score", None)

    print("Station name: ", station["name"],"Lat: ", station["lat"], "Lon: ", station["lon"])
    
    return result
