inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f.readlines()))

def solve(barcode: str) -> str:
    for sz in range(1, len(barcode)):
        ok = True
        buckets = ['?'] * sz
        for i, c in enumerate(barcode):
            b = buckets[i % sz]
            if c == '?':
                continue
            elif b == '?':
                buckets[i % sz] = c
            elif b != c:
                ok = False
                break

        if ok:
            return ''.join(buckets)

    return barcode

ans = 0
for line in [''.join(inpt)]:
    bc = solve(line)
    ans += len(bc)

print(ans) # 1532 (0.143 sec)