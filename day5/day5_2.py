lines = []
with open("in.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

count = 0