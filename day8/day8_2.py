lines = []

with open("in.txt") as f:
    lines = f.readlines()    

phrase = lines[0].split(" ")[-1].strip()
pswd_start = int(lines[1].split(" ")[-1].strip()) + 100000000000000
pswd_len = int(lines[2].split(" ")[-1].strip())

# returns (len, num iterations)
def get_len(idx) -> tuple[int, int]:
    i = 0
    cur_len = len(phrase)
    while cur_len < idx:
        i += 1
        cur_len += i             

    return cur_len, i
len_phr = len(phrase)

def backtrack(idx: int) -> str:      
    while idx >= len_phr:
        l, i = get_len(idx)      
        idx = i + l - idx                       
    return phrase[idx - 1]

pswd = "".join([backtrack(i) for i in range(pswd_start, pswd_start + pswd_len)])
print(pswd)