#
from collections import defaultdict

data = ""
with open("inputs/day2_1.txt") as f_in:
    data = f_in.readline().strip()

def dist(x, y):
    if y < x:
        return len(color_map) - x + y
    elif y > x:
        return y - x
    else:
        return len(color_map)

color_string = "roygbv"
color_map = dict((x, i) for i, x in enumerate(color_string))

s = 0
pos = 0
for c in data:
    s += dist(pos, color_map[c])
    pos = color_map[c]

print(s)

data_counts = defaultdict(int)
for x in data:
    data_counts[x] += 1

c = "r"
s = 0
pos = 0
while sum(list(data_counts.values())) > 0:
    if data_counts[c] > 0:
        s += dist(pos, color_map[c])
        data_counts[c] -= 1
    else:
        for x in color_string[::-1]:
            if data_counts[x] > 0:
                c = x
                break
        s += dist(pos, color_map[c])
        data_counts[c] -= 1
    pos = color_map[c]

print(s)