#

buttons = ""
with open("inputs/day5_1.txt") as f_in:
    buttons = f_in.readlines()[0].strip()

buttons = buttons.split(" ")
buttons = [x.replace("[", "").replace("]", "") for x in buttons]

print(buttons)

def apply_op(n, op):
    if "->" in op:
        r = n.replace(op[0], op[-1])
    elif "*" == op[0]:
        r = str(int(n) * int(op[-1]))
    elif "/" == op[0]:
        r = str(int(n) // int(op[-1]))
    elif "bksp" == op:
        r = str(int(n) // 10)
    elif "oct" == op:
        r = str(oct(int(n)))[2:]
    else:
        r = str(10*int(n) + int(op))
    if len(r) > 4:
        return n
    else:
        return r

def get_reachables(reachables=None, button_presses=None, curr_presses=0, more_presses=1):
    if reachables is None:
        reachables = ["0"]
    if button_presses is None:
        button_presses = [[]]

    if more_presses == 0:
        return reachables

    for i, r in enumerate(reachables):
        if len(button_presses[i]) == curr_presses:
            for b in buttons:
                result = apply_op(r, b)
                if result not in reachables:
                    reachables.append(result)
                    button_presses.append(button_presses[i] + [b])

    return get_reachables(reachables=reachables, button_presses=button_presses, curr_presses=curr_presses+1, more_presses=more_presses-1)
                
reachables = get_reachables(more_presses=3)
print(sum(int(x) for x in reachables))

reachables = get_reachables(more_presses=20)
print(sum(int(x) for x in reachables))