import sys
sys.setrecursionlimit(10000)

lines = []

with open("in.txt") as f:
        lines = f.readlines()

        lines = [line.strip().split(" ") for line in lines]

allC = lines
comps = dict()
for line in lines:
    try:
        comps[line[0]].append(line[1:])        
    except:
        comps[line[0]] = [line[1:]]

    if "from" in line:            
        oldCoords = line[2].split(",")
        x = (-1) * int(oldCoords[0])
        y = (-1) * int(oldCoords[1])
        new = ["is", f"{x},{y}", "from", line[0]]

        try:
            comps[line[-1]].append(new)
        except:
            comps[line[-1]] = [new]        
print(comps)
# reverse from
for line in allC:      
      if "from" in line:            
            oldCoords = line[2].split(",")
            x = (-1) * int(oldCoords[0])
            y = (-1) * int(oldCoords[1])
            new = ["is", f"{x},{y}", "from", line[0]]
            newComps[line[-1]] = new

comps.update(newComps)

def coords(p: str) -> tuple[int, int]:
    desc = comps[p]

    if "at" in desc:
          c = desc[-1].split(",")
          return (int(c[0]), int(c[1]))
    elif "from" in desc:
          other = coords(desc[-1])
          delta = desc[1].split(",")
          return (other[0] + int(delta[0]), other[1] + int(delta[1]))
    elif "between" in desc:
          fir = coords(desc[2])
          sec = coords(desc[4])

          return ((fir[0] + sec[0]) / 2, (fir[1] + sec[1]) / 2)

print(coords("X"))