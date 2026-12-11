inpt = []
with open('input.txt') as f:
    inpt = f.readlines()

arr = [[*s.strip()] for s in inpt]

m, n = len(arr), len(arr[0])

ans = 0
for r in range(m):
    for c in range(n):
        if arr[r][c] == '.':
            continue
        for sz in range(1, min(m, n)):
            if r+sz >= m or c+sz >= n:
                break
            ans += (arr[r][c] == arr[r+sz][c] == arr[r][c+sz] == arr[r+sz][c+sz] == '#')

print(ans) # 398 (0.121 sec)