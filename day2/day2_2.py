from util.aoc_util import in_file

program = in_file()
col_map = {
    "r": 6,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

rearg_prog = sorted(program, key=lambda c: col_map[c], reverse=True)
print(rearg_prog)

current = "r"
count = 0

for char in rearg_prog:    
    if char == current:
        count += 6        
        current = char
        continue

    count += (col_map[char] - col_map[current]) % 6    
    current = char
    

print(count)