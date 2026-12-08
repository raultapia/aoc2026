import itertools
from functools import reduce


def make_operation(p):
    if 'bksp' in p:
        return lambda x: x // 10
    elif 'oct' in p:
        return lambda x: int(oct(x)[2:])
    elif '>' in p:
        return lambda x: int(str(x).replace(p[0], p[3]))
    elif '/' in p:
        return lambda x: x // int(p[1])
    elif '*' in p:
        return lambda x: x * int(p[1])
    else:
        return lambda x: x * 10 + int(p)


result = set()
with open('aoc.txt') as f:
    buttons = f.read().strip().replace('[', '').replace(']', '').split()
    operations = {b: make_operation(b) for b in buttons}
    for n in range(1, 4):
        for perm in itertools.product(buttons, repeat=n):
            result.add(reduce(lambda x, p: operations[p](x), perm, 0))

print(sum(result))
