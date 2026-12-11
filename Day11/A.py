inpt = []
fileName = 'input.txt'

if __name__ == '__main__':
    from sys import argv
    if len(argv) > 1:
        fileName = argv[1]

with open(fileName) as f:
    inpt = list(map(str.strip, f))

acc = 2026
for line in inpt:
    if 'if' in line:
        line += ' else acc'
    exec(line)

print(acc) # 10899657 (0.048 sec)