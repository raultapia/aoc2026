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

print(min(graph, key=lambda light: max(search(graph, light).values())))
