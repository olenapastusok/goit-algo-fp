import heapq

def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    
    priority_queue = [(0, start)]
    
    # Словник для збереження шляхів (батьківських вершин)
    predecessors = {vertex: None for vertex in graph}

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

           
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_vertex
              
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, predecessors


graph = {
    'A': {'B': 5, 'C': 10},
    'B': {'A': 5, 'D': 3, 'E': 2},
    'C': {'A': 10, 'F': 1},
    'D': {'B': 3, 'G': 4},
    'E': {'B': 2, 'G': 6},
    'F': {'C': 1, 'G': 8},
    'G': {'D': 4, 'E': 6, 'F': 8}
}

start_node = 'A'
distances, paths = dijkstra(graph, start_node)

print(f"Найкоротші відстані від вершини {start_node}:")
for vertex, distance in distances.items():
    print(f"До {vertex}: {distance}")