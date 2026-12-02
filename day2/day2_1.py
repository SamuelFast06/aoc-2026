from util.aoc_util import in_file

program = in_file()
col_map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

current = "r"
count = 0

for char in program:    
    if char == current:
        count += 6        
        current = char
        continue

    count += (col_map[char] - col_map[current]) % 6    
    current = char
    

print(count)