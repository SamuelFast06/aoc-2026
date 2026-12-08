lines = []

with open("in.txt") as f:
        lines = f.readlines()

        lines = [line.strip().split(" ") for line in lines]

comps = {line[0]: line[1:] for line in lines}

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

c = coords("SHOVEL")
print(f"{int(c[0])},{int(c[1])}")