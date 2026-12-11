inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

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

from collections import deque
q = deque([idx for idx in deg if deg[idx] < 4])
while len(q) > 1:
    idx = q.popleft()
    for j in adj[idx]:
        deg[j] -= 1
        if deg[j] == 3:
            q.append(j)
print(q[0])

# outer = [idx for idx in adj if deg[idx] < 4]
# inner = [idx for idx in adj if deg[idx] == 4]

# while len(inner) > 1:
#     for c in outer:
#         for j in adj[c]:
#             deg[j] -= 1
#             adj[j].remove(c)
#         del deg[c]
#         del adj[c]

#     outer = [idx for idx in adj if deg[idx] < 4]
#     inner = [idx for idx in adj if deg[idx] == 4]

# print(inner[0]) # 551 (0.083 sec)