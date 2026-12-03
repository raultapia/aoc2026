def is_tree(x):
    return all(t == '#' for t in x)


result = 0
with open('aoc.txt') as f:
    map = [[c for c in row.strip()] for row in f]
    rows = len(map)
    cols = len(map[0])
    for i in range(rows):
        for j in range(cols):
            if is_tree([map[i][j]]):
                for k in range(1, min(rows - i, cols - j)):
                    corners = [map[i][j], map[i][j + k], map[i + k][j + k], map[i + k][j]]
                    result += int(is_tree(corners))

print(result)
