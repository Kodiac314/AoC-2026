inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

# inpt = """Seed: abcde
# Password start: 60
# Password length: 8""".split('\n')

s_seed, s_start, s_len = inpt

sd = [*s_seed[6:]]
start = int(s_start[16:]) + 100_000_000_000_000
length = int(s_len[17:])

from math import isqrt
def get(idx) -> str:
    n = len(sd)
    while idx >= n:
        rem = idx - n
        # n + k(k+1)/2 <= idx
        # k^2/2 + k/2 <= idx - n
        # 0.5 k^2 + 0.5 k - rem = 0
        # k^2 + k - 2*rem = 0
        # k = (-1 + sqrt(1 - 4*1*(-2 rem))) / 2
        # k = (-1 + sqrt(1 + 8*rem)) / 2
        k = (-1 + isqrt(1 + 8*rem)) // 2
        block_start = n + k*(k+1)//2
        offset = idx - block_start
        idx = 2*k - offset
    return sd[idx]

ret = [get(i) for i in range(start-1, start-1 + length)]
print(''.join(ret)) # smbwqfsnrsmbfqnw (0.201 sec)
