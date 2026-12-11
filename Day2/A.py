inpt = ''
with open('input.txt') as f:
    inpt = f.readlines()[0]

O = 'roygbv' * 2

pos = 'r'
ans = 0

for c in inpt:
    idx = O.find(pos)
    ans += 1 + O[idx+1:].find(c)
    pos = c

print(ans) # 3415 (0.171 sec)