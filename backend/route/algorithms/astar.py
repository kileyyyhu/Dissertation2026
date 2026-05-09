import heapq

def heuristic(node, end):
    return 0

def astar(rail_network, start, end):
    priority_queue = []

    heapq.heappush(priority_queue, (0, start))
    
    came_from = {}

    # f(n) = g(n) + h(n)
    g_score = { node: float("inf") for node in rail_network }
    g_score [start] = 0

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