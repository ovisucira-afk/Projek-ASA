from collections import deque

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

def bfs(graph, start, goal):
    queue = deque([(start, [start], 0)])
    visited = {start}

    while queue:
        node, path, cost = queue.popleft()

        if node == goal:
            return path, cost, len(visited)

        if node in graph:
            for neighbor, edge_cost in graph[node]:

                if neighbor not in visited:
                    visited.add(neighbor)

                    queue.append(
                        (
                            neighbor,
                            path + [neighbor],
                            cost + edge_cost
                        )
                    )

    return None


path, cost, visited = bfs(graph, 'T', 'N')

print("Algoritma BFS")
print("Jalur :", " -> ".join(path))
print("Biaya :", round(cost, 2))
print("Node dikunjungi :", visited)