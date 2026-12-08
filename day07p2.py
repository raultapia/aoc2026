import numpy as np

names = {}
equations = []
with open('aoc.txt') as f:
    for line in f:
        if 'is at' in line:
            n, value = line.strip().split(' is at ')
            equations.append(({n: 1}, tuple(int(v) for v in value.split(','))))
        elif 'is between' in line:
            n, rest = line.strip().split(' is between ')
            p1, p2 = rest.split(' and ')
            equations.append(({n: 2, p1: -1, p2: -1}, (0, 0)))
        else:
            n, rest = line.strip().split(' is ')
            offset, p1 = rest.split(' from ')
            equations.append(({n: 1, p1: -1}, tuple(int(v) for v in offset.split(','))))
        for name in equations[-1][0]:
            names.setdefault(name, len(names))

A = np.zeros((len(equations), len(names)))
b = np.zeros((len(equations), 2))
for i, (coefficients, value) in enumerate(equations):
    for name, c in coefficients.items():
        A[i, names[name]] += c
    b[i] = value

solution = np.linalg.lstsq(A, b, rcond=None)[0]
print(*np.rint(solution[names['X']]).astype(int), sep=',')
