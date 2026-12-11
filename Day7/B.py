inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

import z3 # type: ignore[import-untyped]
solver = z3.Solver()

mp = {}
def get(name):
    if name not in mp:
        mp[name] = [z3.Real(f"{name}_x"), z3.Real(f"{name}_y")]
    return mp[name]

for line in inpt:
    if 'is at' in line:
        var, coord = line.split(' is at ')
        x, y = map(int, coord.split(','))
        vx, vy = get(var)
        solver.add(vx == x, vy == y)

    elif 'from' in line:
        var, coord_from = line.split(' is ')
        coord, rel = coord_from.split(' from ')
        dx, dy = map(int, coord.split(','))

        vx, vy = get(var)
        rx, ry = get(rel)
        solver.add(vx == rx + dx, vy == ry + dy)

    elif 'is between' in line:
        var, other = line.split(' is between ')
        vA, vB = other.split(' and ')

        vx, vy = get(var)
        ax, ay = get(vA)
        bx, by = get(vB)

        solver.add(2*vx == ax + bx, 2*vy == ay + by)

if solver.check() == z3.sat:
    model = solver.model()
    vx, vy = get('X')
    x, y = model[vx], model[vy]
    print(f"{x},{y}") # 14955,13453 (0.474 sec)
else:
    print('ERR unsat')