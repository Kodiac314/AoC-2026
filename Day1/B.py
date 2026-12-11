inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f.readlines()))

from collections import Counter
ct = Counter(inpt)
s = sorted(ct.keys(), key=lambda k: ct[k], reverse=False)

a, b, c = map(int, s[:3])

print(a * b * c) # 163021374 (0.055 sec)
