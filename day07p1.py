def meanpoint(p1, p2):
    return ((p1[0] + p2[0]) // 2, (p1[1] + p2[1]) // 2)


dictionary = dict()
with open('aoc.txt') as f:
    for line in f:
        if 'is at' in line:
            x = line.strip().split(' is at ')
            dictionary[x[0]] = lambda _, x=x: tuple(int(v) for v in x[1].split(','))
        elif 'is between' in line:
            x = line.strip().split(' is between ')
            p1, p2 = x[1].split(' and ')
            dictionary[x[0]] = lambda d, p1=p1, p2=p2: meanpoint(d[p1](d), d[p2](d))
        else:
            x = line.strip().split(' is ')
            offset, p1 = x[1].split(' from ')
            offset = tuple(int(v) for v in offset.split(','))
            dictionary[x[0]] = lambda d, offset=offset, p1=p1: tuple(a + b for a, b in zip(d[p1](d), offset))

print(*dictionary['SHOVEL'](dictionary), sep=',')
