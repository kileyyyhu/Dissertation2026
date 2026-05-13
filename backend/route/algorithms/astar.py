import heapq
from math import radians, sin, cos, sqrt, atan2
from ..services.crsSearch import get_station_location_by_crs

#def heuristic(node, end):
    #return 0

heuristic_cache = {}

def heuristic(start, end):

    cache_key = (start, end)

    if cache_key in heuristic_cache:
        return heuristic_cache[cache_key]
    
    start_station = get_station_location_by_crs(start)
    end_station = get_station_location_by_crs(end)

    if not start_station or not end_station:
        return 0
    
    lat1,lon1 = start_station["lat"], start_station["lon"]
    lat2, lon2 = end_station["lat"], end_station["lon"]

    # Haversine heuristic
    # earth
    R = 6371

    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)

    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2

    c = 2 * atan2(sqrt(a), sqrt(1-a))

    # travel time between start and end station
    distance_in_mins = (R*c)*0.8
    heuristic_cache[cache_key] = distance_in_mins

    return distance_in_mins

def astar(rail_network, start, end):

    if start not in rail_network or end not in rail_network:
        return None
    
    priority_queue = []

    heapq.heappush(
        priority_queue, 
        (heuristic(start, end), start)
    )
    
    came_from = {}

    # f(n) = g(n) + h(n)
    g_score = { node: float("inf") for node in rail_network }
    g_score[start] = 0

    visited = set()

    while priority_queue:
        current_f, current_node = heapq.heappop(priority_queue)

        if current_node in visited:
            continue

        visited.add(current_node)

        #test
        #print("VISITING: ", current_node)

        if current_node == end:
            path = []

            while current_node in came_from:
                path.append(current_node)
                
                current_node = came_from[current_node]

            path.append(start)
            path.reverse()

            #test
            #print("FINAL PATH: ", path)

            return path
            
        for neighbor, cost in rail_network.get(current_node, {}).items():
            new_cost = g_score[current_node] + cost

            if new_cost < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current_node

                g_score[neighbor] = new_cost

                f_score = new_cost + heuristic(neighbor, end)

                heapq.heappush(priority_queue, (f_score, neighbor))

    return None