from collections import deque


def search(graph, start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for neighbor in graph[light]:
            if neighbor not in distance:
                distance[neighbor] = distance[light] + 1
                queue.append(neighbor)
    return distance


graph = {}
with open('aoc.txt') as f:
    for line in f:
        light, neighbors = line.strip().split('-')
        light = int(light)
        for n in neighbors.split(','):
            graph.setdefault(light, set()).add(int(n))
            graph.setdefault(int(n), set()).add(light)

corners = [light for light in graph if len(graph[light]) == 2]
d0 = search(graph, corners[0])
n = max(d0.values()) // 2 + 1
c1 = next(c for c in corners if d0[c] == n - 1)
d1 = search(graph, c1)
grid = {light: ((d0[light] + d1[light] - (n - 1)) // 2, (d0[light] - d1[light] + (n - 1)) // 2) for light in graph}

targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

orientations = [
    lambda r, c: (r, c), lambda r, c: (c, -r), lambda r, c: (-r, -c), lambda r, c: (-c, r),
    lambda r, c: (c, r), lambda r, c: (r, -c), lambda r, c: (-c, -r), lambda r, c: (-r, c),
]

for turn in orientations:
    x, y = turn(*grid[1])
    dx, dy = targets[1][0] - x, targets[1][1] - y
    def position(light): return (turn(*grid[light])[0] + dx, turn(*grid[light])[1] + dy)
    if all(position(light) == target for light, target in targets.items()):
        print(*position(2026), sep=',')
