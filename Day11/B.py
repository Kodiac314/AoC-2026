inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

acc = [[2026, 2026]]
for line in inpt[::-1]:

    nacc = []

    pts = line.split()

    if len(pts) == 5: # no if
        if pts[2] == 'acc':
            shift = int(pts[4])
            nacc = [[r[0] - shift, r[1] - shift] for r in acc]
        else:
            shift = int(pts[2])
            nacc = [[shift - r[1], shift - r[0]] for r in acc]

    # acc = acc + X if acc <> cutoff
    elif pts[2] == 'acc':
        shift = int(pts[4])
        cutoff = int(pts[8])

        # acc = acc + SHIFT if acc < cutoff
        if pts[7] == '<':
            for r in acc:
                pr = [r[0] - shift, r[1] - shift]
                if pr[0] < cutoff:
                    nacc.append([pr[0], min(pr[1], cutoff - 1)])
                if cutoff <= r[1]:
                    nacc.append([max(cutoff, r[0]), r[1]])

        # acc = acc + shift if acc > cutoff
        else:
            for r in acc:
                pr = [r[0] - shift, r[1] - shift]
                if pr[1] > cutoff:
                    nacc.append([max(cutoff+1, pr[0]), pr[1]])
                if r[0] <= cutoff:
                    nacc.append([r[0], min(cutoff, r[1])])

    # acc = shift - acc if acc <> cutoff
    else:
        shift = int(pts[2])
        cutoff = int(pts[8])

        # acc = shift - acc if acc < cutoff
        if pts[7] == '<':
            for r in acc:
                pr = [shift - r[1], shift - r[0]]
                if pr[0] < cutoff:
                    nacc.append([pr[0], min(pr[1], cutoff-1)])
                if cutoff <= r[1]:
                    nacc.append([max(cutoff, r[0]), r[1]])

        # acc = shift - acc if acc > cutoff
        else:
            for r in acc:
                pr = [shift - r[1], shift - r[0]]
                if pr[1] > cutoff:
                    nacc.append([max(cutoff+1, pr[0]), pr[1]])
                if r[0] <= cutoff:
                    nacc.append([r[0], min(cutoff, r[1])])

    nacc.sort(reverse=True)
    acc.clear()
    while nacc:
        r = nacc.pop()
        if not acc or acc[-1][1] + 1 < r[0]:
            acc.append(r)
        else:
            acc[-1][1] = max(acc[-1][1], r[1])

    ans = 0
    for r in acc:
        ans += r[1] - r[0] + 1
    print(ans, len(acc))

# ans = 0
# for r in acc:
#     ans += r[1] - r[0] + 1
# print(ans) # 174664516251382 (0.441 sec)

"""
        VALS            : len(acc) : ratio
    --------------------|----------|-------
          1,736,211,592 :       1  : 1e-9
        565,206,981,400 :     401  : 7e-10
     87,332,258,125,691 :  61,776  :
    174,664,516,251,382 : 123,552  :
"""