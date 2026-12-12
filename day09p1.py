def init(f):
    lines = [row.strip() for row in f if row.strip()]
    rows, cols = len(lines), len(lines[0])
    border = ['#'] * (cols + 2)
    matrix = [border] + [['#'] + list(row) + ['#'] for row in lines] + [border[:]]
    return matrix, rows, cols


def is_valid(m, c):
    d = {'|': [True, False, True, False],
         '-': [False, True, False, True],
         'F': [False, True, True, False],
         '7': [False, False, True, True],
         'L': [True, True, False, False],
         'J': [True, False, False, True]}
    if d[c][0] and m[0] in ['#', '-', 'L', 'J']:
        return False
    if d[c][1] and m[1] in ['#', '|', 'F', 'L']:
        return False
    if d[c][2] and m[2] in ['#', '-', 'F', '7']:
        return False
    if d[c][3] and m[3] in ['#', '|', '7', 'J']:
        return False
    if not d[c][0] and m[0] in ['|', 'F', '7']:
        return False
    if not d[c][1] and m[1] in ['-', '7', 'J']:
        return False
    if not d[c][2] and m[2] in ['|', 'L', 'J']:
        return False
    if not d[c][3] and m[3] in ['-', 'F', 'L']:
        return False
    return True


def get_valid(m, idx):
    valid = ''
    sm = [m[idx[0] - 1][idx[1]], m[idx[0]][idx[1] + 1], m[idx[0] + 1][idx[1]], m[idx[0]][idx[1] - 1]]
    for x in ('|', '-', 'F', '7', 'L', 'J'):
        if is_valid(sm, x):
            valid += x
    return valid


def fill(matrix):
    rows, cols = len(matrix) - 2, len(matrix[0]) - 2
    n0 = 0
    n1 = sum((x.count('.') for x in matrix))
    while n0 != n1:
        for i in range(1, rows + 1):
            for j in range(1, cols + 1):
                if matrix[i][j] != '.':
                    continue
                valid = get_valid(matrix, (i, j))
                if len(valid) == 1:
                    matrix[i][j] = valid
        n0 = n1
        n1 = sum((x.count('.') for x in matrix))


def score(matrix):
    rows, cols = len(matrix) - 2, len(matrix[0]) - 2
    result = 0
    d = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    for i in range(1, rows + 1):
        for j in range(1, cols + 1):
            if matrix[i][j] in d:
                result += d[matrix[i][j]] * (i + (j - 1) * 1000)
    return result


with open('aoc.txt') as f:
    matrix, rows, cols = init(f)
    fill(matrix)
    print(score(matrix))
