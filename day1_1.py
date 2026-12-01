from util.aoc_util import read_in
import numpy as np

lines = read_in()

d = dict()

for line in lines:
    try:
        d[int(line)] += 1
    except:
        d[int(line)] = 1

nums = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
nums = list(nums.keys())[:3]

print(np.prod(np.array(nums)))