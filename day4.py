#

data = []
with open("inputs/day4_1.txt") as f_in:
    data = f_in.readlines()

for i in range(len(data)):
    data[i] = data[i].strip()

LETTERS = "roygbv"

def cost_func(s):
    # If all question marks, then any instruction satisfies
    # Similar if all qusetion marks except one set character
    if s.count("?") >= len(s) - 1:
        return 1

    for group_len in range(1, len(s)):
        s_temp = s
        while len(s_temp) % group_len != 0:
            s_temp += "?"

        groups = [s_temp[i:i+group_len] for i in range(0, len(s_temp), group_len)]
        satisfied = True
        for i in range(group_len):
            c_set = set()
            for j in range(len(groups)):
                if groups[j][i] != "?":
                    c_set.add(groups[j][i])
            if len(c_set) > 1:
                satisfied = False
                break

        if satisfied:
            return group_len

    return len(s)


    """groups = []
    for 
    
    pattern = []
    i = 0
    while i < len(s):
        if len(pattern) == 0:
            pattern.append(s[i])
        else:
            p_i = i % len(pattern)
            if pattern[p_i] == "?" and s[i] != "?":
                pattern[p_i] = s[i]
                i = 0
                continue
            elif s[i] != "?" and pattern[p_i] != s[i]:
                pattern.insert(p_i, s[i])
                i = 0
                continue
                
        i += 1 """
    return len(pattern)

sum = 0
for d in data:
    sum += cost_func(d)
print(sum)

data = "".join(data)
print(cost_func(data))