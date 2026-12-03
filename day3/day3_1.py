from util.aoc_util import in_lines

lines = in_lines()

height = len(lines)
width = len(lines[0])

count = 0

for i in range(height - 1):
    for k in range(width - 1):
        if lines[i][k] == '.':
            continue

        size = min(height - i, width - k)
        
        for s in range(1, size):                     
            if lines[i][k + s] == "#" and lines[i + s][k] == "#" and lines[i + s][k + s] == "#":
                count += 1
            

print(count)