inpt = []
with open('input.txt') as f:
    inpt = f.readlines()

arr = [[*s.strip()] for s in inpt]

m, n = len(arr), len(arr[0])

""" O(n^4) 7.7 seconds """

# ans = 0
# for r in range(m):
#     for c in range(n):
#         for sz in range(1, min(m, n)):
#             if r+sz >= m or c+sz >= n:
#                 break
#             for i in range(sz):
#                 ans += (arr[r][c+i] == arr[r+sz-i][c] == arr[r+i][c+sz] == arr[r+sz][c+sz-i] == '#')
# print(ans) # 2076


""" O(TREES ^ 2) = O(n^4) but faster """

ans = 0
trees = [(r, c) for r in range(m) for c in range(n) if arr[r][c] == '#']
T = set(trees)

for i in range(len(trees)):
    ri, ci = trees[i]
    for j in range(len(trees)):
        if i == j: continue

        rj, cj = trees[j]

        if ci >= cj or ri < rj:
            continue

        dr, dc = rj - ri, cj - ci

        p3 = (ri - dc, ci + dr)
        p4 = (rj - dc, cj + dr)

        ans += (p3 in T) and (p4 in T)

print(ans) # 2076 (0.622 sec)
