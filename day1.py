#
from collections import defaultdict

data = []
with open("inputs/day1_1.txt") as f_in:
    data = f_in.readlines()

data_values = defaultdict(int)

for x in data:
    data_values[int(x)] += 1
    
data_values = dict(sorted(data_values.items(), key=lambda item: item[1], reverse=True))

product = 1
for x in list(data_values.keys())[:3]:
    product *= x

print(product)

product = 1
for x in list(data_values.keys())[-3:]:
    product *= x

print(product)