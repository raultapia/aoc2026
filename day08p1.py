with open('aoc.txt') as f:
    x = f.read().strip().splitlines()
    seed = x[0].split(': ')[1]
    start = int(x[1].split(': ')[1])
    length = int(x[2].split(': ')[1])

    k = 0
    while len(seed) < start + length:
        seed += seed[k:2 * k + 1][::-1]
        k += 1

print(seed[start - 1:start + length - 1])
