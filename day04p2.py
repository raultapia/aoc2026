def cost(s):
    for k in range(1, len(s) + 1):
        if all(len(set(s[r::k]) - {'?'}) <= 1 for r in range(k)):
            return k
    return len(s)


result = 0
with open('aoc.txt') as f:
    barcode = f.read().replace('\n', '')
    result = cost(barcode)

print(result)
