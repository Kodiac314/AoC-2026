inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f.read().split('\n\n')))

import heapq
from collections import deque
Pt = tuple[int, int]

INF = (1 << 31) - 1

def solve(grid: list[list[str]], robots: list[Pt], shelters: list[Pt]) -> int:

    dist = [[INF] * N for _ in range(M)]

    def adj(r: int, c: int) -> list[Pt]:
        return [
            (r + i, c + j)
            for (i, j) in ((-1, 0), (1, 0), (0, -1), (0, 1))
            if 0 <= r + i < M and 0 <= c + j < N
        ]

    q = deque(shelters)
    for r, c in shelters:
        dist[r][c] = 0

    while q:
        r, c = q.popleft()
        d = dist[r][c]
        for nr, nc in adj(r, c):
            if grid[nr][nc] != '#' and dist[nr][nc] == INF:
                dist[nr][nc] = d + 1
                q.append((nr, nc))

    def heuristic(state):
        return max(dist[r][c] for (r, c) in state)

    mp = set()
    pq = [(0, 0, robots)] # [heuristic, dist, state]
    mp.add(str(robots))

    ans = INF
    while pq:
        _, d, state = heapq.heappop(pq)

        if state == shelters:
            ans = min(ans, d)
            break

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            next_state = [
                (r + dr, c + dc) if grid[r + dr][c + dc] != '#' else (r, c)
                for r, c in state
            ]

            hs = str(next_state)
            if hs in mp:
                continue
            mp.add(hs)

            next_h = heuristic(next_state) + d + 1

            heapq.heappush(pq, (next_h, d + 1, next_state))

    return ans

ans = 1
for __grid in inpt:
    grid = [[*row] for row in __grid.split('\n')]
    M = len(grid)
    N = len(grid[0])

    robots = [(1, c) for c in range(N) if grid[1][c] == '@']
    shelters = [(M-2, c) for c in range(N) if grid[M-2][c] == 'S']

    t = solve(grid, robots, shelters)
    ans *= t

print(ans) # 594958000 (4.705 sec)

"""
          BFS       |           A*
    ----------------+-----------------------
    Path : len(mp)  | Path: len(pq): len(mp)
      26 :   61_938 |  26 :  2_815 :   7_203
      25 : >732_261 |  25 : 69_118 : 126_211
     >30 : >749_125 |  35 : 36_011 :  80_712
      56 :  344_525 |  56 :  5_751 :  29_715
    >443 : >367_287 | 467 :  3_553 : 149_239
"""