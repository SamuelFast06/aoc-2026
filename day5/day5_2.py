from itertools import product
import sys

# need more depth for the recursions
sys.setrecursionlimit(10000)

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
    old = cur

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
    return old if len(cur) > 4 else cur

def solve(cur: str):
    if int(cur) in nums:
        return
    nums.add(int(cur))

    news = [handleCmd(cur, cmd) for cmd in cmds]    
    
    for new in news:
        solve(new)

solve("0")
print(sum(nums))