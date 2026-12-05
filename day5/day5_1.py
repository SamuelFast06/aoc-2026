from itertools import product

line = ""
with open("in.txt") as f:
    line = f.read()    

cmds = line.split()
cmds = [cmd.replace("[", "").replace("]", "") for cmd in cmds]

nums = set()

def intTobase(num: int, base: int) -> str:
    if num == 0:
        return "0"
    
    new = ""

    while num > 0:
        new += str(num % base)
        num = int(num / base)

    return new[::-1]

# assume the numbers in the commands are max 1 digit long
def handleCmd(cur: str, cmd: str) -> str:
    if len(cmd) == 1:
        if cur == "0":
            cur = cmd
        else:
            cur +=  cmd
    elif cmd[0] == "*":
        cur = str(int(cur) * int(cmd[1:]))
    elif cmd[0] == "/":
        cur = str(int(int(cur) / int(cmd[1:])))
    elif cmd[1:3] == "->":
        cur = cur.replace(cmd[0], cmd[3])
    elif cmd == "oct":
        cur = intTobase(int(cur), 8)
    elif cmd == "bksp":
        if len(cur) == 1:
            cur = "0"
        else:
            cur = cur[:-1]

    return cur

for i in range(1, 4):
    perms = product(range(len(cmds)), repeat=i)
    
    for perm in perms:        
        num = "0"
        for c in range(i):            
            num = handleCmd(num, cmds[perm[c]])

        nums.add(int(num))

print(sum(nums))