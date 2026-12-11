inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

# inpt = """Seed: abcde
# Password start: 60
# Password length: 8""".split('\n')

s_seed, s_start, s_len = inpt

sd = [*s_seed[6:]]
start = int(s_start[s_start.find(': ') + 1:])
length = int(s_len[s_len.find(': ') + 1:])

# print(sd, start, length)

l, r = 0, 1
while len(sd) < start + length + 1:

    sd.extend(
        sd[l:r][::-1]
    )

    l += 1
    r += 2

# print(''.join(sd))

print(''.join(sd)[start-1 : start + length - 1]) # swnsfqwnmbfqwrwn (0.196 sec)