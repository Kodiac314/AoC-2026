inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

# inpt = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3""".split('\n')

from collections import defaultdict

adj: dict[int, list[int]] = defaultdict(list)
deg: dict[int, int] = defaultdict(int)
for line in inpt:
    _idx, nxt = line.split('-')
    idx = int(_idx)
    for jdx in map(int, nxt.split(',')):
        adj[idx].append(jdx)
        adj[jdx].append(idx)
        deg[idx] += 1
        deg[jdx] += 1

n = int(len(adj) ** 0.5)

grid: list[list[int]] = [[0 for _ in range(n)] for _ in range(n)]
used = set()

topleft = next(idx for idx in adj if deg[idx] == 2)

grid[0][0] = topleft
used.add(topleft)

def ring(x, y, idx):
    if (x, y) in [(0, 0), (0, n-1), (n-1, 0), (n-1, n-1)]:
        return len(adj[idx]) == 2
    elif x in (0, n-1) or y in (0, n-1):
        return len(adj[idx]) == 3
    else:
        return len(adj[idx]) == 4

# BFS
from collections import deque
q = deque([(0, 1), (1, 0)])
while q:
    x, y = q.popleft()

    up = adj[grid[x][y-1]] if y > 0 else []
    lf = adj[grid[x-1][y]] if x > 0 else []
    vals = []
    if not up:
        vals = lf
    elif not lf:
        vals = up
    else:
        vals = [idx for idx in up if idx in lf]
    vals = [idx for idx in vals if idx not in used and ring(x, y, idx)]

    v = vals[0]
    grid[x][y] = v
    used.add(v)

    if x < n-1: q.append((x+1, y))
    if x == 0 and y < n-1: q.append((x, y+1))

# for row in grid:
#     print('--'.join(str(cell) for cell in row))
#     if row != grid[-1]: print('|  ' * (n-1) + '|')
# exit()

def find(G: list[list[int]], val: int) -> tuple[int, int]:
    for r in range(n):
        for c in range(n):
            if G[r][c] == val:
                return (r, c)
    return (-1, -1)

CHK = [[47, 30], [29, 59], [56, 35]]

for flip in range(4):

    ng: list[list[int]] = [row.copy() for row in grid]

    if flip == 1:
        # [x, y] => [x, n-1-y]
        ng.reverse()
    elif flip == 2:
        # [x, y] -> [y, x]
        for x in range(n):
            for y in range(n):
                ng[y][x] = grid[x][y]
    elif flip == 3:
        # [x, y] => [y, n-1-x]
        for x in range(n):
            for y in range(n):
                ng[y][n-1-x] = grid[x][y]

    for rot in range(4):
        # [x, y] -> [n-1-y, x]
        ng = [list(col)[::-1] for col in zip(*ng)]

        V: list[list[int]] = [list(find(ng, i)) for i in (1, 2, 3)]

        dx, dy = CHK[0][0] - V[0][0], CHK[0][1] - V[0][1]

        ok = True
        for i in range(len(V)):
            if (CHK[i][0] - V[i][0], CHK[i][1] - V[i][1]) != (dx, dy):
                ok = False
                break
        if ok:
            x, y = find(ng, 2026)
            x, y = x + dx, y + dy
            print(x, y, sep=',') # 41,53 (0.151 sec)
            exit(0)
