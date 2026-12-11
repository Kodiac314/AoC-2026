inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

from collections import deque

mp: dict[str, list[int] | list[float]] = {}
q: deque[list] = deque([])

for line in inpt:
    if 'is at' in line:
        var, coord = line.split(' is at ')
        x, y = map(int, coord.split(','))
        mp[var] = [x, y]
    elif 'from' in line:
        var, coord_from = line.split(' is ')
        coord, rel_var = coord_from.split(' from ')
        x, y = map(int, coord.split(','))
        q.append([var, x, y, rel_var])
    elif 'is between' in line:
        var, other = line.split(' is between ')
        A, B = other.split(' and ')
        q.append([var, A, B])

while q:
    args = q.popleft()
    if len(args) == 4:
        var, x, y, rel = args
        if rel not in mp:
            q.append(args)
            continue
        rx, ry = mp[rel]
        mp[var] = [x + rx, y + ry]
    else:
        var, A, B = args
        if A not in mp or B not in mp:
            q.append(args)
            continue
        x1, y1 = mp[A]
        x2, y2 = mp[B]
        mp[var] = [(x1 + x2) / 2, (y1 + y2) / 2]

    if 'SHOVEL' in mp:
        break

print('SHOVEL', mp['SHOVEL']) # 17179,18476 (0.108 sec)