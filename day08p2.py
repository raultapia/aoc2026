def letter(seed, p):
    while p >= len(seed):
        d = p - len(seed)
        n = int(((8 * d + 1) ** 0.5 - 1) / 2)
        while n * (n + 1) // 2 > d:
            n -= 1
        while (n + 1) * (n + 2) // 2 <= d:
            n += 1
        start = len(seed) + n * (n + 1) // 2
        N = n + 1
        j = p - start
        p = 2 * N - 2 - j
    return seed[p]


with open('aoc.txt') as f:
    x = f.read().strip().splitlines()
    seed = x[0].split(': ')[1]
    start = int(x[1].split(': ')[1]) + 100000000000000
    length = int(x[2].split(': ')[1])

print(''.join(letter(seed, start - 1 + i) for i in range(length)))
