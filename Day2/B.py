inpt = ''
with open('input.txt') as f:
    inpt = f.readlines()[0]

from collections import Counter
ct = Counter(inpt)
inpt = ''.join(i*ct[i] for i in 'oygbvr'[::-1])


O = 'roygbv' * 2

pos = 'r'
ans = 0

for c in inpt:
    idx = O.find(pos)
    ans += 1 + O[idx+1:].find(c)
    pos = c

print(ans) # 5467 (0.066 sec)