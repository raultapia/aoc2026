with open('aoc.txt') as f:
    ids = [int(n) for n in f]
    s = list(set(ids))
    c = [ids.count(x) for x in s]
    s = [x for _, x in sorted(zip(c, s), reverse=False)]
    result = s[0] * s[1] * s[2]
    print(result)
