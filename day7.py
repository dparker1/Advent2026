#

with open("inputs/day7_1.txt") as f_in:
    data = f_in.readlines()

data = [x.strip() for x in data]

# Part 1
class Node:
    def __init__(self, name, loc=None, dependencies=None, dist=None, op=None):
        self.name = name
        self.loc = loc
        self.dependencies = dependencies
        self.dist = dist
        self.op = op

    def __repr__(self):
        return f"|{self.name}: {self.loc}, {self.dependencies}, {self.dist}, {self.op}|"

    def get_loc(self):
        if self.loc is None:
            self.resolve()
        return self.loc

    def update_from_node(self, node):
        self.loc = node.loc
        self.dependencies = node.dependencies
        self.dist = node.dist
        self.op = node.op

    def resolve(self):
        if self.op == "from":
            d1_loc = self.dependencies[0].get_loc()
            self.loc = (self.dist[0] + d1_loc[0], self.dist[1] + d1_loc[1])
        if self.op == "between":
            d1_loc = self.dependencies[0].get_loc()
            d2_loc = self.dependencies[1].get_loc()
            x = (d1_loc[0] + d2_loc[0]) // 2
            y = (d1_loc[1] + d2_loc[1]) // 2
            self.loc = (x, y)

nodes = {}
for row in data:
    name, info = row.split(" is ")
    new_names = []
    new_nodes = []
    if "at" in info:
        p = info.replace("at ", "").split(",")
        p = (int(p[0]), int(p[1]))
        new_node = Node(name, loc=p)
    else:
        if "between" in info:
            new_names = info.replace("between ", "").split(" and ")
            new_nodes = [Node(x) if x not in nodes else nodes[x] for x in new_names]
            new_node = Node(name, dependencies=new_nodes, op="between")
        else:
            p, new_names = info.split(" from ")
            new_names = [new_names]
            p = p.split(",")
            p = (int(p[0]), int(p[1]))
            new_nodes = [Node(x) if x not in nodes else nodes[x] for x in new_names]
            new_node = Node(name, dependencies=new_nodes, dist=p, op="from")

    if name in nodes:
        nodes[name].update_from_node(new_node)
    else:
        nodes[name] = new_node

    for x, y in zip(new_names, new_nodes):
        if x not in nodes:
            nodes[x] = y

print(nodes["SHOVEL"].get_loc())


# Part 2 requires different approach as X is only in the clause of a between
import sympy as sp

class SymbolDict(dict):
    def __missing__(self, key):
        self[key] = sp.Symbol(key)
        return self[key]

sp_symbols = SymbolDict()
x_constraints, y_constraints = [], []

for row in data:
    name, info = row.split(" is ")
    curr_symbol = sp_symbols[name]
    if "at" in info:
        p = info.replace("at ", "").split(",")
        x, y = (int(p[0]), int(p[1]))
        x_constraints.append(curr_symbol - x)
        y_constraints.append(curr_symbol - y)
    elif "between" in info:
        a, b = info.replace("between ", "").split(" and ")
        eq = 2 * curr_symbol - sp_symbols[a] - sp_symbols[b]
        x_constraints.append(eq)
        y_constraints.append(eq)
    else:
        p, b = info.split(" from ")
        p = p.split(",")
        p = (int(p[0]), int(p[1]))
        x_constraints.append(curr_symbol - sp_symbols[b] - p[0])
        y_constraints.append(curr_symbol - sp_symbols[b] - p[1])

nodes = sorted(sp_symbols)
ordered_symbols = [sp_symbols[x] for x in nodes]
(solution_x,) = sp.linsolve(x_constraints, ordered_symbols)
(solution_y,) = sp.linsolve(y_constraints, ordered_symbols)
solution = {name: (x, y) for name, x, y in zip(nodes, solution_x, solution_y) if x.is_number and y.is_number}

print(solution["SHOVEL"])
print(solution["X"])