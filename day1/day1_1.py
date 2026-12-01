from util.aoc_util import in_lines
import numpy as np

in_lines = in_lines()

d = dict()

for line in in_lines:
    try:
        d[int(line)] += 1
    except:
        d[int(line)] = 1

nums = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
nums = list(nums.keys())[:3]

print(np.prod(np.array(nums)))