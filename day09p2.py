from collections import deque


def init(f):
    lines = [row.strip() for row in f if row.strip()]
    rows, cols = len(lines), len(lines[0])
    border = ['#'] * (cols + 2)
    matrix = [border] + [['#'] + [('|-F7LJ' if ch == '.' else ch) for ch in row] + ['#'] for row in lines] + [border[:]]
    return matrix, rows, cols


def is_valid(m, c):
    d = {'|': [True, False, True, False],
         '-': [False, True, False, True],
         'F': [False, True, True, False],
         '7': [False, False, True, True],
         'L': [True, True, False, False],
         'J': [True, False, False, True]}
    if d[c][0] and all(ch in '#-LJ' for ch in m[0]):
        return False
    if d[c][1] and all(ch in '#|FL' for ch in m[1]):
        return False
    if d[c][2] and all(ch in '#-F7' for ch in m[2]):
        return False
    if d[c][3] and all(ch in '#|7J' for ch in m[3]):
        return False
    if not d[c][0] and all(ch in '|F7' for ch in m[0]):
        return False
    if not d[c][1] and all(ch in '-7J' for ch in m[1]):
        return False
    if not d[c][2] and all(ch in '|LJ' for ch in m[2]):
        return False
    if not d[c][3] and all(ch in '-FL' for ch in m[3]):
        return False
    return True


def get_valid(m, idx):
    valid = ''
    sm = [m[idx[0] - 1][idx[1]], m[idx[0]][idx[1] + 1], m[idx[0] + 1][idx[1]], m[idx[0]][idx[1] - 1]]
    for x in get(m, idx):
        if is_valid(sm, x) and not closes_small_loop(m, idx, x):
            valid += x
    return valid


def closes_small_loop(m, c, x):
    d = {'|': [(-1, 0), (1, 0)], '-': [(0, 1), (0, -1)], 'F': [(0, 1), (1, 0)],
         '7': [(1, 0), (0, -1)], 'L': [(-1, 0), (0, 1)], 'J': [(-1, 0), (0, -1)]}
    a, b = [(c[0] + dr, c[1] + dc) for dr, dc in d[x]]
    for first, target in ((a, b), (b, a)):
        prev, cur, steps = c, first, 1
        while True:
            ch = get(m, cur)
            if ch == '#':
                break
            nxt = [(cur[0] + dr, cur[1] + dc) for dr, dc in d[ch[0]] if all((dr, dc) in d[y] for y in ch)]
            if prev not in nxt:
                break
            nxt.remove(prev)
            steps += 1
            if not nxt:
                if cur == target and steps != total:
                    return True
                break
            prev, cur = cur, nxt[0]
            if cur == c:
                if prev == target and steps != total:
                    return True
                break
    return False


def fill(matrix, cells=None):
    rows, cols = len(matrix) - 2, len(matrix[0]) - 2
    everything = cells is None
    if cells is None:
        cells = [(i, j) for i in range(1, rows + 1) for j in range(1, cols + 1)]
    before = sum(len(ch) > 1 for row in matrix for ch in row)
    queue = deque(cells)
    while queue:
        i, j = queue.popleft()
        for a, b in ((i, j), (i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if matrix[a][b] == '#' or len(matrix[a][b]) == 1:
                continue
            valid = get_valid(matrix, (a, b))
            if not valid:
                return False
            if valid != matrix[a][b]:
                matrix[a][b] = valid
                queue.append((a, b))
    if everything and sum(len(ch) > 1 for row in matrix for ch in row) != before:
        return fill(matrix)
    return True


def score(matrix):
    rows, cols = len(matrix) - 2, len(matrix[0]) - 2
    result = 0
    d = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if matrix[i][j] in d:
                result += d[matrix[i][j]] * (i + (j - 1) * 1000)
    return result


def get(m, i):
    return m[i[0]][i[1]]


def get_next(c, p, v):
    if v == '|':
        options = [(c[0] - 1, c[1]), (c[0] + 1, c[1])]
    elif v == '-':
        options = [(c[0], c[1] - 1), (c[0], c[1] + 1)]
    elif v == 'F':
        options = [(c[0] + 1, c[1]), (c[0], c[1] + 1)]
    elif v == '7':
        options = [(c[0] + 1, c[1]), (c[0], c[1] - 1)]
    elif v == 'L':
        options = [(c[0] - 1, c[1]), (c[0], c[1] + 1)]
    elif v == 'J':
        options = [(c[0] - 1, c[1]), (c[0], c[1] - 1)]
    else:
        options = []
    return options[0] if options[1] == p else options[1]


def backtrack(stack):
    while stack:
        saved, previous, current, visited, options = stack[-1]
        if options:
            matrix = [row[:] for row in saved]
            matrix[current[0]][current[1]] = options.popleft()
            if not fill(matrix, [current]):
                continue
            return matrix, previous, current, set(visited)
        stack.pop()
    return []


with open('aoc.txt') as f:
    matrix, rows, cols = init(f)
    total = sum(ch != '#' for row in matrix for ch in row)
    fill(matrix)

    start = next((i, j) for i in range(rows + 2) for j in range(cols + 2) if len(matrix[i][j]) == 1 and matrix[i][j] != '#')
    previous, current = start, get_next(start, None, get(matrix, start))
    visited = {start}
    stack = []

    while True:
        if current == start:
            if len(visited) == total:
                break
            matrix, previous, current, visited = backtrack(stack)
        elif current in visited:
            matrix, previous, current, visited = backtrack(stack)
        elif len(get(matrix, current)) > 1:
            options = deque(get_valid(matrix, current))
            stack.append(([row[:] for row in matrix], previous, current, set(visited), options))
            matrix, previous, current, visited = backtrack(stack)
        else:
            visited.add(current)
            previous, current = current, get_next(current, previous, get(matrix, current))

    print(score(matrix))
