#

data = []
with open("inputs/day3_1.txt") as f_in:
    data = f_in.readlines()

for i in range(len(data)):
    data[i] = data[i].strip()

count = 0
N = len(data)
for r in range(N):
    for c in range(N):
        if data[r][c] == "#":
            D = min(N, N - r, N - c)
            for d in range(1, D):
                if data[r + d][c] == "#" and data[r][c + d] == "#" and data[r + d][c + d] == "#":
                    count += 1
print(count)

count = 0
for r in range(N):
    for c in range(N):
        if data[r][c] == "#":
            for d_y in range(0, N - r):
                for d_x in range(1, N - c):
                    if ((r + d_y + d_x >= N) or (c + d_x - d_y < 0) or (c + d_x - d_y >= N) or (c - d_y < 0)):
                        break
                    if ((data[r + d_y][c + d_x] == "#") and (data[r + d_x][c - d_y] == "#") and (data[r + d_y + d_x][c + d_x - d_y] == "#")):
                        count += 1
print(count)