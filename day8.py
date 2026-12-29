#

import math

with open("inputs/day8_1.txt") as f_in:
    data = f_in.readlines()

data = [x.strip() for x in data]

seed = data[0].split(": ")[-1]
pos = int(data[1].split(": ")[-1])
length = int(data[2].split(": ")[-1])

# Part 1
result = seed
i = 0
while len(result) < pos + length:
    result = result + result[i:2*i+1][::-1]
    i += 1

print(result[pos-1:pos+length-1])

# Part 2
def map_char(seed, i):
    len_seed = len(seed)
    while i >= len_seed:
        n = i - len_seed
        block = (math.isqrt(1 + 8*n) - 1)//2
        d = n - block * (block + 1) // 2
        i = 2 * block - d
    return seed[i]

pos = 100000000000000 + pos
result = ""
for i in range(pos-1, pos+length-1):
    result += map_char(seed, i)

print(result)