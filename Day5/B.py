inpt = []
with open('input.txt') as f:
    inpt = list(map(str.strip, f))

inpt = inpt[0].split()

def isnum(s):
    return all(c.isdigit() for c in s)

def solve(start) -> list[int]:
    ret = []
    for msg in inpt:
        msg = msg[1:-1]
        num = start
        if isnum(msg): # [A]
            num = int(str(start) + msg)
        elif msg[0] == '*' and isnum(msg[1:]): # [*A]
            num = start * int(msg[1:])
        elif msg[0] == '/' and isnum(msg[1:]): # [/A]
            num = start // int(msg[1:])
        elif '->' in msg: # [A->B]
            a, b = msg.split('->')
            num = int(str(start).replace(a, b))
        elif msg == 'oct': # [oct]
            num = int( oct(start)[2:] )
        elif msg == 'bksp': # [bksp]
            num = int('0' + str(start)[:-1])

        if 0 <= num <= 9999:
            ret.append(num)

    return ret


ans = 0
q = [0]
vis = [True] + [False] * 9999

while q:
    nq = []
    for x in q:
        ans += x
        nq.extend( solve(x) )
    ns = set(nq)
    q = [x for x in ns if not vis[x]]
    for x in q: vis[x] = True

print(ans) # 37933554 (0.139 seconds)
