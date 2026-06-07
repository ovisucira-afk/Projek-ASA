import heapq

graph = {
    'T': [('SB', 4.3), ('PD', 3.9), ('BU', 3.9)],
    'SB': [('SW', 4.6)],
    'SW': [('BM', 4.2)],
    'BM': [('PP', 3.8)],
    'PP': [('BJ', 3.7)],
    'BJ': [('KU', 3.7)],
    'KU': [('D', 3.7)],
    'D': [('GN', 3.8)],
    'GN': [('GA', 3.8)],
    'GA': [('L', 3.1)],
    'L': [('WJ', 2.7)],
    'WJ': [('KJ', 3.0)],
    'KJ': [('J', 2.0)],
    'J': [('R', 2.0)],
    'R': [('H', 2.0)],
    'H': [('N', 2.0)],
    
    'PD': [('PS', 3.5)],
    'PS': [('BM', 4.2)],

    'BU': [('KR', 3.1)],
    'KR': [('JB', 3.7)],
    'JB': [('M', 3.6)],
    'M': [('KW', 3.6)],
    'KW': [('KL', 3.2)],
    'KL': [('WP', 3.2)],
    'WP': [('KJ', 2.9)]
}

def reconstruct_path(parent, start, goal):

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


def dijkstra(graph, start):

    pq = [(0, start)]

    distances = {start: 0}
    parent = {start: None}

    visited_count = 0

    while pq:

        current_cost, current_node = heapq.heappop(pq)

        if current_cost > distances[current_node]:
            continue

        visited_count += 1

        if current_node in graph:

            for neighbor, edge_cost in graph[current_node]:

                new_cost = current_cost + edge_cost

                if (
                    neighbor not in distances
                    or
                    new_cost < distances[neighbor]
                ):

                    distances[neighbor] = new_cost
                    parent[neighbor] = current_node

                    heapq.heappush(
                        pq,
                        (
                            new_cost,
                            neighbor
                        )
                    )

    return distances, parent, visited_count


distances, parent, visited = dijkstra(graph, 'T')

path = reconstruct_path(parent, 'T', 'N')

print("Algoritma Dijkstra")
print("Jalur :", " -> ".join(path))
print("Biaya :", round(distances['N'], 2))
print("Node dikunjungi :", visited)