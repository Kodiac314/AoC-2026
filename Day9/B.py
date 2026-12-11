inpt = []
fileName = 'sample.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

# from sys import setrecursionlimit
# setrecursionlimit(20_000)

""" Solve `easy` cells """

M, N = len(inpt), len(inpt[0])

states = [
    [
        set(
            '#' if c==0 or c==N+1 or r==0 or r==M+1
            else inpt[r-1][c-1] if inpt[r-1][c-1] != '.'
            else '|-F7LJ'
        )
        for c in range(N+2)
    ]
    for r in range(M+2)
]

LF = set('-7J')
RT = set('-FL')
UP = set('|LJ')
DN = set('|F7')

change = True
while change:
    change = False
    for r in range(1, M+1):
        for c in range(1, N+1):

            if not (states[r][c-1] & RT) and states[r][c] & LF:
                states[r][c] -= LF
                change = True
            if not (states[r][c+1] & LF) and states[r][c] & RT:
                states[r][c] -= RT
                change = True
            if not (states[r-1][c] & DN) and states[r][c] & UP:
                states[r][c] -= UP
                change = True
            if not (states[r+1][c] & UP) and states[r][c] & DN:
                states[r][c] -= DN
                change = True

            if states[r][c-1].issubset(RT) and states[r][c+1].issubset(LF) and states[r][c] != set('-'):
                states[r][c] = set('-')
                change = True
            if states[r][c-1].issubset(RT) and states[r-1][c].issubset(DN) and states[r][c] != set('J'):
                states[r][c] = set('J')
                change = True
            if states[r][c-1].issubset(RT) and states[r+1][c].issubset(UP) and states[r][c] != set('7'):
                states[r][c] = set('7')
                change = True
            if states[r-1][c].issubset(DN) and states[r+1][c].issubset(UP) and states[r][c] != set('|'):
                states[r][c] = set('|')
                change = True
            if states[r-1][c].issubset(DN) and states[r][c+1].issubset(LF) and states[r][c] != set('L'):
                states[r][c] = set('L')
                change = True
            if states[r+1][c].issubset(UP) and states[r][c+1].issubset(LF) and states[r][c] != set('F'):
                states[r][c] = set('F')
                change = True


""" DFS backtrack to solve remaining cells """

ADJ = {
    '#': [],
    '|': [(-1, 0), (1, 0)],
    '-': [(0, -1), (0, 1)],
    'F': [(1, 0), (0, 1)],
    '7': [(1, 0), (0, -1)],
    'L': [(-1, 0), (0, 1)],
    'J': [(-1, 0), (0, -1)]
}
adj = lambda r, c, ch: [
    (r + i, c + j)
    for (i, j) in ADJ[ch]
    if 0 < r + i <= M and 0 < c + j <= N
]

grid = [['.' if len(ch)>1 else next(iter(ch)) for ch in row] for row in states]
vis = [[False] * (N+1) for _ in range(M+1)]
empty = sum(row.count('.') for row in grid)

sr, sc = next(
    (r, c) for r in range(1, M + 1) for c in range(1, N + 1) if grid[r][c] != '#'
)

def nok(ch, dir_set) -> bool:
    return ch != '.' and ch not in dir_set
def can(ch, dir_set) -> bool:
    return ch != '.' and ch != '#' and ch in dir_set

def valid(ch, r, c) -> bool:
    match ch:
        case '-':
            if nok(grid[r][c-1], RT) or nok(grid[r][c+1], LF):
                return False
            if can(grid[r-1][c], DN) or can(grid[r+1][c], UP):
                return False
        case '|':
            if nok(grid[r-1][c], DN) or nok(grid[r+1][c], UP):
                return False
            if can(grid[r][c-1], RT) or can(grid[r][c+1], LF):
                return False
        case 'F':
            if nok(grid[r+1][c], UP) or nok(grid[r][c+1], LF):
                return False
            if can(grid[r-1][c], DN) or can(grid[r][c-1], RT):
                return False
        case '7':
            if nok(grid[r][c-1], RT) or nok(grid[r+1][c], UP):
                return False
            if can(grid[r-1][c], DN) or can(grid[r][c+1], LF):
                return False
        case 'L':
            if nok(grid[r-1][c], DN) or nok(grid[r][c+1], LF):
                return False
            if can(grid[r+1][c], UP) or can(grid[r][c-1], RT):
                return False
        case 'J':
            if nok(grid[r][c-1], RT) or nok(grid[r-1][c], DN):
                return False
            if can(grid[r+1][c], UP) or can(grid[r][c+1], LF):
                return False
    return True

def dfs(r, c) -> bool:
    global empty

    if vis[r][c]:
        return (r, c) == (sr, sc) and empty == 0

    vis[r][c] = True

    if grid[r][c] == '#':
        return False

    if grid[r][c] != '.':
        # Step to next cell
        for nr, nc in adj(r, c, grid[r][c]):
            if not vis[nr][nc] or ((nr, nc) == (sr, sc) and empty == 0):
                if dfs(nr, nc):
                    return True
        # Small cycle formed
        vis[r][c] = False
        return False

    for ch in states[r][c]:
        if not valid(ch, r, c):
            continue
        grid[r][c] = ch
        empty -= 1

        # print(f"{(r,c)=} SET {ch}")
        # print(*[''.join(row) for row in grid], sep='\n', end='\n\n')

        for nr, nc in adj(r, c, ch):
            if not vis[nr][nc] or ((nr, nc) == (sr, sc) and empty == 0):
                if dfs(nr, nc):
                    return True
        grid[r][c] = '.'
        empty += 1

    vis[r][c] = False
    return False

dfs(sr, sc)

print(*[''.join(row) for row in grid], sep='\n')


# Calculate score for the circuit

BASE_TIME = {'#':0, '|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}

ans = 0
for r in range(1, M+1):
    for c in range(1, N+1):
        ans += (1 + r-1 + 1000*(c-1)) * BASE_TIME[grid[r][c]]

print(ans)
