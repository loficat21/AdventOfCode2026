import numpy as np

input = np.loadtxt("input.txt", dtype=int)
numtimes = {}

for value in input:
    if value not in numtimes:
        numtimes[value] = 1
    else:
        x = numtimes[value]
        numtimes.update({value: (x + 1)})

sorted_nums = dict(sorted(numtimes.items(), key=lambda item: item[1], reverse=True))
l = list(sorted_nums.keys())
print(l[0] * l[1] * l[2]) # part 1 solution
print(l[-1] * l[-2] * l[-3]) # part 2 solution
