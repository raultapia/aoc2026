from itertools import combinations


def is_tree(x):
    return all(t == '#' for t in x)


with open('aoc.txt') as f:
    map = [[c for c in row.strip()] for row in f]
    trees = [(i, j) for i in range(len(map)) for j in range(len(map[0])) if is_tree(map[i][j])]
    tree_set = set(trees)

    result = 0
    for (i1, j1), (i2, j2) in combinations(trees, 2):
        di, dj = i2 - i1, j2 - j1
        for si, sj in ((dj, -di), (-dj, di)):
            if (i1 + si, j1 + sj) in tree_set and (i2 + si, j2 + sj) in tree_set:
                result += 0.25


print(int(result))
