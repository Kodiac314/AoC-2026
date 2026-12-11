inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f.read().split('\n\n')))

from collections import deque
Pt = tuple[int, int]

def adj(r: int, c: int) -> list[Pt]:
    return [
        (r + i, c + j)
        for (i, j) in ((-1, 0), (1, 0), (0, -1), (0, 1))
        if 0 <= r + i < M and 0 <= c + j < N
    ]

INF = (1 << 32) - 1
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

    return sum(dist[r][c] for (r, c) in robots)

ans = 1
for __grid in inpt:
    grid = [[*row] for row in __grid.split('\n')]
    M = len(grid)
    N = len(grid[0])

    robots = [(r, c) for r in range(M) for c in range(N) if grid[r][c] == '@']
    shelters = [(r, c) for r in range(M) for c in range(N) if grid[r][c] == 'S']

    ans *= solve(grid, robots, shelters)

print(ans) # 30594170880 (0.205 sec)