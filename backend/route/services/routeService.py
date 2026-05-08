import json
from pathlib import Path
from services.crsSearch import get_crs
from algorithms.astar import astar

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BASE_DIR / "data" / "rail_network.json"

with open(DATA_PATH, "r", encoding="utf-8") as f:
    railNetwork = json.load(f)

def get_route(start, end, scenario):
    start_crs = get_crs(start)
    end_crs = get_crs(end)

    rail_network = railNetwork[scenario]

    path = astar(rail_network, start_crs, end_crs)

    return path