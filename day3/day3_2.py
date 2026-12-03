from util.aoc_util import in_lines

lines = in_lines()

height = len(lines)
width = len(lines[0])

count = 0

for i in range(height - 1):
    for k in range(width - 1):
        size = min(height - i, width - k)
        
        for s in range(1, size):    
            for r in range(s):                  
                if lines[i][k + r] == '#' and lines[i + r][k + s] == "#" and lines[i + s - r][k] == "#" and lines[i + s][k + s - r] == "#":                    
                    count += 1
            

print(count)