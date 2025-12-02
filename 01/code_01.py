import sys

pos = 50
code = 0

for line in sys.stdin:
    dir = -1 if line[0] == "L" else 1
    dist = int(line[1:])
    pos = (pos + dir * dist) % 100
    if pos == 0:
        code += 1

print(code)
