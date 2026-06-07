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

def greedy(graph, start, goal):
    current = start
    path = [current]
    total_cost = 0
    visited_nodes = 1

    while current != goal:

        if current not in graph:
            return None

        next_node, cost = min(graph[current], key=lambda x: x[1])

        path.append(next_node)
        total_cost += cost
        current = next_node
        visited_nodes += 1

    return path, total_cost, visited_nodes


path, cost, visited = greedy(graph, 'T', 'N')

print("Algoritma Greedy")
print("Jalur :", " -> ".join(path))
print("Biaya :", round(cost, 2))
print("Node dikunjungi :", visited)