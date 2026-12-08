lines = []

with open("in.txt") as f:
    lines = f.readlines()    

phrase = lines[0].split(" ")[-1].strip()
pswd_start = int(lines[1].split(" ")[-1].strip()) + 100000000000000
pswd_len = int(lines[2].split(" ")[-1].strip())

i = 1
while len(phrase) < pswd_start + pswd_len:
    phrase += phrase[i-1:2*i-1][::-1]
    phrase = phrase[1:]        
    pswd_start -= i    
    i += 1    
    print(i)

pswd = phrase[pswd_start-1: pswd_start-1 + pswd_len]
print(pswd_start, pswd_len)
print(pswd)