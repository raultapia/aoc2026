pattern = "oygbvr"
distance = 0

with open('aoc.txt') as f:
    program = next(f).strip()
    while program:
        distance += 6
        cnt = 0
        for p in pattern[::-1]:
            if p in program:
                program = program.replace(p, '', 1)
                break
            cnt += 1
        pattern = pattern[6 - cnt:] + pattern[:6 - cnt]
        distance -= cnt

print(distance)
