import sys

pos = 50
code = 0

for line in sys.stdin:
    dir = -1 if line[0] == "L" else 1
    dist = int(line[1:])
    if dir == -1:
        pos = 100 if pos == 0 else pos
        pos -= dist
        code += abs((pos - 1) // 100)
    else:
        pos += dist
        code += pos // 100
    
    pos = pos % 100

print(code)
