pattern = "oygbvr"
distance = 0

with open('aoc.txt') as f:
    program = next(f).strip()
    for waypoint in program:
        i = pattern.index(waypoint) + 1
        pattern = pattern[i:] + pattern[:i]
        distance += i

print(distance)
