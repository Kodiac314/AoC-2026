inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

inpt = inpt[0].split()

def isnum(s):
    return all(c.isdigit() for c in s)

def solve(buttons) -> int:
    num = 0
    for msg in buttons:
        msg = msg[1:-1]

        if isnum(msg): # [A]
            num = int(str(num) + msg)
        elif msg[0] == '*' and isnum(msg[1:]): # [*A]
            num *= int(msg[1:])
        elif msg[0] == '/' and isnum(msg[1:]): # [/A]
            num //= int(msg[1:])
        elif '->' in msg:
            a, b = msg.split('->')
            num = int(str(num).replace(a, b))
        elif msg == 'oct':
            num = int( oct(num)[2:] )
        elif msg == 'bksp':
            num = int('0' + str(num)[:-1])
    return num

vals = set()
for x in inpt:
    for y in inpt:
        for z in inpt:
            v = solve([x, y, z])
            vals.add(v)
            # print(f"{x} {y} {z} => {v}")

print(sum(vals)) # 24948 (0.11 sec)