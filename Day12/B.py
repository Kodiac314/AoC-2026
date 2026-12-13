inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = f.read().split('\n\n')

rooms = {}
base_room = {}
for i in range(0, len(inpt), 3):
    name = inpt[i].strip()[6:-2]
    rooms[name] = [[*x] for x in inpt[i+1].split('\n')]
    base_room[name] = [[*x] for x in inpt[i+2].split('\n')]


from collections import deque
import heapq

char = str
Grid = list[list[char]]
Pt = tuple[int, int]
STATE = list[list[int]]

INF = (1 << 128) - 1
DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def debug(s: STATE) -> None:
    f = lambda x: f"{x:^3}" if x != INF else ' X '
    for row in s:
        print(''.join(map(f, row)))
    print()

def bfs(grid: Grid) -> STATE:
    n = len(grid)
    ret = [[0] * 4 for _ in range(4)]

    PTS = [
        (0,     n // 2), # Top
        (n - 1, n // 2), # Bottom
        (n // 2, 0),     # Left
        (n // 2, n - 1)  # Right
    ]

    for i, (sr, sc) in enumerate(PTS[:3]):
        dist = [[INF] * n for _ in range(n)]
        q = deque([(sr, sc)])
        dist[sr][sc] = 0

        while q:
            r, c = q.popleft()
            for dr, dc in DIRECTIONS:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < n and 0 <= nc < n):
                    continue
                if grid[nr][nc] == '.' and dist[nr][nc] == INF:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))

        for j, (r, c) in enumerate(PTS):
            if i <= j: ret[i][j] = ret[j][i] = dist[r][c]

    return ret


def side_cells(n: int, side: int) -> list[tuple[int, int]]:
    if side == 0:   # Up (top row)
        return [(0, c) for c in range(n)]
    elif side == 1: # Down (bottom row)
        return [(n - 1, c) for c in range(n)]
    elif side == 2: # Left (left col)
        return [(r, 0) for r in range(n)]
    else:           # Right (right col)
        return [(r, n - 1) for r in range(n)]

def bfs_plus(grid: Grid, dist_map: dict[str, STATE]) -> STATE:
    n = len(grid)
    ret = [[0] * 4 for _ in range(4)]

    for start_side in range(3):
        # dist[row][col][side] = shortest path from any open cell on start_side
        dist = [[[INF] * 4 for _ in range(n)] for _ in range(n)]
        heap: list[tuple[int, int, int, int]] = []

        # Add all n cells on start_side at distance 0
        for r, c in side_cells(n, start_side):
            dist[r][c][start_side] = 0
            heapq.heappush(heap, (0, r, c, start_side))

        while heap:
            curr_dist, r, c, s = heapq.heappop(heap)
            if curr_dist > dist[r][c][s]:
                continue

            cell_weights = dist_map[grid[r][c]][s]

            # Internal travel
            for next_side in range(4):
                w = cell_weights[next_side]
                if w < INF and curr_dist + w < dist[r][c][next_side]:
                    dist[r][c][next_side] = curr_dist + w
                    heapq.heappush(heap, (curr_dist + w, r, c, next_side))

            # Step across border
            dr, dc = DIRECTIONS[s]
            nr, nc, ns = r + dr, c + dc, s ^ 1
            if 0 <= nr < n and 0 <= nc < n and curr_dist + 1 < dist[nr][nc][ns]:
                dist[nr][nc][ns] = curr_dist + 1
                heapq.heappush(heap, (curr_dist + 1, nr, nc, ns))

        # Keep the single minimum distance reaching any cell on each end_side
        for end_side in range(start_side + 1, 4):
                ret[start_side][end_side] = ret[end_side][start_side] = min(
                    dist[r][c][end_side] for r, c in side_cells(n, end_side)
                )

    return ret


dp: list[dict[str, STATE]] = [{}]

for k in rooms.keys():
    dp[0][k] = bfs(base_room[k])

for i in range(1, 9):
    dp.append({})
    for k in rooms.keys():
        dp[i][k] = bfs_plus(rooms[k], dp[i-1])

ans = bfs_plus(rooms['T'], dp[-1])

print(ans[2][3]) # 969026638395306

def path(grid: Grid, dist_map: dict[str, STATE]) -> list[Pt]:
    n = len(grid)
    par = [[(-1, -1) for _ in range(n)] for _ in range(n)]

    dist = [[[INF] * 4 for _ in range(n)] for _ in range(n)]
    heap: list[tuple[int, int, int, int, Pt]] = []

    dist[n // 2][0][2] = 0
    heapq.heappush(heap, (0, n // 2, 0, 2, (n // 2, 0)))

    while heap:
        curr_dist, r, c, s, p = heapq.heappop(heap)
        if curr_dist > dist[r][c][s]:
            continue

        cell_weights = dist_map[grid[r][c]][s]
        par[r][c] = p

        for next_side in range(4):
            w = cell_weights[next_side]
            if w < INF and curr_dist + w < dist[r][c][next_side]:
                dist[r][c][next_side] = curr_dist + w
                heapq.heappush(heap, (curr_dist + w, r, c, next_side, p))
        dr, dc = DIRECTIONS[s]
        nr, nc, ns = r + dr, c + dc, s ^ 1
        if 0 <= nr < n and 0 <= nc < n and curr_dist + 1 < dist[nr][nc][ns]:
            dist[nr][nc][ns] = curr_dist + 1
            heapq.heappush(heap, (curr_dist + 1, nr, nc, ns, (r, c)))

    r, c = n // 2, n - 1
    ans = [(r, c)]

    while par[r][c] != (r, c):
        r, c = par[r][c]
        ans.append((r, c))

    return ans


def to_char(s: STATE) -> char:
    '╋, ━, ┃, ┏, ┓, ┗, ┛, ┣, ┫, ┳, ┻'

    up = any(0 < x < INF for x in s[0])
    dn = any(0 < x < INF for x in s[1])
    lf = any(0 < x < INF for x in s[2])
    rt = any(0 < x < INF for x in s[3])

    mask = (up << 3) | (dn << 2) | (lf << 1) | rt

    # Fall back to ASCII if unicode not supported
    # return [' ', ' ', ' ', '-', ' ', 'F', '7', 'T', ' ', 'L', 'J', 'W', '|', 't', 'l', '+'][mask]

    return [' ', ' ', ' ', '━', ' ', '┏', '┓', '┳', ' ', '┗', '┛', '┻', '┃', '┣', '┫', '╋'][mask]


sym = {k : to_char(v) for k, v in dp[-1].items()}

HIGHLIGHT = '\033[1;93m'
LOWLIGHT = '\033[90m'
END = '\033[0m'

on_path = set(path(rooms['T'], dp[-1]))

for r, row in enumerate(rooms['T']):
    for c, x in enumerate(row):
        print(HIGHLIGHT if (r, c) in on_path else LOWLIGHT, end='')
        print(sym[x], end=END)
    print()
