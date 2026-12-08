from collections import deque


def make_operation(p):
    if 'bksp' in p:
        return lambda x: x // 10
    elif 'oct' in p:
        return lambda x: int(oct(x)[2:])
    elif '>' in p:
        return lambda x: int(str(x).replace(p[0], p[3]))
    elif '/' in p:
        return lambda x: x // int(p[1:])
    elif '*' in p:
        return lambda x: x * int(p[1:])
    else:
        return lambda x: x * 10 + int(p)


result = {0}
with open('aoc.txt') as f:
    buttons = f.read().strip().replace('[', '').replace(']', '').split()
    operations = [make_operation(b) for b in buttons]

    q = deque([0])
    while q:
        x = q.popleft()
        for op in operations:
            y = op(x)
            if y <= 9999 and y not in result:
                result.add(y)
                q.append(y)

print(sum(result))
