inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))


# print(*inpt, sep='\n', end='\n\n')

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

# def debug(__s: list[list[set[str]]]) -> None:
#     for __row in __s:
#         for __char in __row:
#             if len(__char) == 1:
#                 print(next(iter(__char)), end='')
#             else:
#                 print('.', end='')
#         print()
#     print()

LF = set('-7J')
RT = set('-FL')
UP = set('|LJ')
DN = set('|F7')

# debug(states)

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

# debug(states)

BASE_TIME = {'#':0, '|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}

ans = 0

for r in range(1, M+1):
    for c in range(1, N+1):
        if len(states[r][c]) == 1:
            ans += (1 + r-1 + 1000*(c-1)) * BASE_TIME[next(iter(states[r][c]))]

print(ans) # 7976009703 (1.561 sec)
