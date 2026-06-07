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

heuristics = {
    'T': 29,
    'SB': 27,
    'SW': 25,
    'BM': 22,
    'PP': 20,
    'BJ': 18,
    'KU': 16,
    'D': 14,
    'GN': 12,
    'GA': 10,
    'L': 8,
    'WJ': 7,
    'KJ': 5,
    'J': 4,
    'R': 3,
    'H': 1,
    'N': 0,

    'PD': 26,
    'PS': 24,

    'BU': 24,
    'KR': 22,
    'JB': 19,
    'M': 16,
    'KW': 13,
    'KL': 10,
    'WP': 7
}

def gbfs(start, goal):

    visited = set()
    priority_queue = []

    heapq.heappush(
        priority_queue,
        (heuristics[start], start, [start], 0)
    )

    while priority_queue:

        h, current, path, cost = heapq.heappop(priority_queue)

        if current == goal:
            visited.add(current)
            return path, cost, len(visited)

        if current not in visited:

            visited.add(current)

            if current in graph:

                for neighbor, edge_cost in graph[current]:

                    if neighbor not in visited:

                        heapq.heappush(
                            priority_queue,
                            (
                                heuristics[neighbor],
                                neighbor,
                                path + [neighbor],
                                cost + edge_cost
                            )
                        )

    return None


result = gbfs('T', 'N')

if result:

    path, cost, visited = result

    print("Algoritma GBFS")
    print("Jalur :", " -> ".join(path))
    print("Biaya :", round(cost, 2))
    print("Node dikunjungi :", visited)