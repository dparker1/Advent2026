#

from collections import defaultdict
import queue
import numpy as np

data = []
with open("inputs/day6_1.txt") as f_in:
    data = f_in.readlines()

data = [x.strip().split("-") for x in data]
data = [[x[0], x[1].split(",")] for x in data]

points = set()

for x in data:
    points.add(int(x[0]))
    for y in x[1]:
        points.add(int(y))

conns = set()
for x in data:
    for y in x[1]:
        conns.add((int(x[0]), int(y)))
        conns.add((int(y), int(x[0])))

point_counts = defaultdict(int)
for x in conns:
    point_counts[x[0]] += 1

N = int(np.sqrt(len(points)))
grid = np.zeros((N, N), dtype=int)

def constraint_number(p):
    if((p[0] == 0) or (p[0] == N - 1) or (p[1] == 0) or (p[1] == N - 1)):
        if(((p[0] == 0)     and (p[1] == 0)) or 
           ((p[0] == N - 1) and (p[1] == 0)) or
           ((p[0] == 0)     and (p[1] == N - 1)) or
           ((p[0] == N - 1) and (p[1] == N - 1))):
            return 2
        else:
            return 3
    return 4
    
used = set()
next_queue = queue.Queue()
next_queue.put((0, 0))
while not next_queue.empty():
    curr = next_queue.get()
    if grid[curr] != 0:
        continue
    constraint_n = constraint_number(curr)
    candidates = {k for k, v in point_counts.items() if v == constraint_n}
    candidates = candidates - used
    constraints = set()
    for d in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
        if((curr[0] + d[0] < 0) or (curr[1] + d[1] < 0) or (curr[0] + d[0] > N - 1) or (curr[1] + d[1] > N - 1)):
            continue
        p = grid[curr[0] + d[0], curr[1] + d[1]]
        if p != 0:
            candidates = candidates.intersection({x[1] for x in conns if x[0] == p})
    grid[curr] = candidates.pop()
    used.add(grid[curr])
    if curr[0] < N - 1 and grid[(curr[0] + 1, curr[1])] == 0:
        next_queue.put((curr[0] + 1, curr[1]))
    if curr[1] < N - 1 and grid[(curr[0], curr[1] + 1)] == 0:
        next_queue.put((curr[0], curr[1] + 1))

print(grid[N // 2, N // 2])

with open("inputs/day6_2.txt") as f_in:
    coords = f_in.readlines()
coords = [x.strip().split(",") for x in coords]
coords = [(int(x[0]), int(x[1])) for x in coords]

coord_diffs = []
for i in range(1, 3):
    coord_diffs.append((coords[0][0] - coords[i][0], coords[0][1] - coords[i][1]))

def get_diffs(g):
    cs = [np.where(g == x) for x in range(1, 4)]
    diffs = []
    for i in range(1, 3):
        diffs.append((cs[0][0] - cs[i][0], cs[0][1] - cs[i][1]))
    return diffs

halt = False
for t in [lambda z: z, np.transpose]:
    for r in [0, 1, 2, 3]:
        grid_temp = np.rot90(t(grid), r)
        diffs = get_diffs(grid_temp)
        if all([diffs[i] == coord_diffs[i] for i in range(2)]):
            halt = True
            break
    if halt:
        break

c1 = np.where(grid_temp == 1)
c2026 = np.where(grid_temp == 2026)

c_diff = (c2026[0] - c1[0], c2026[1] - c1[1])

print((coords[0][0] + c_diff[0], coords[0][1] + c_diff[1]))
