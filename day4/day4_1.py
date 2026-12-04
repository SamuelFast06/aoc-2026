lines = []
with open("in.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

count = 0

for line in lines:    
    line = list(line)
    for l in range(1, len(line) + 1):        
        code = line[:l]            
        found = True

        for idx in range(l, len(line)):
            found = True
            cur = line[idx]            
            codeIdx = idx % l
            if cur == "?":
                continue            
            elif code[codeIdx] == "?":
                code[codeIdx] = cur
            elif cur != code[codeIdx]:
                found = False                
                break
        if found:            
            count += len(code)
            break

print(count)
