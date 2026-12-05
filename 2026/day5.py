import re
# turn the button imputs into lambda functions
def btnToFunc(button):
    if re.match(r"\[\d\]", button):
        d = int(button[1])
        return lambda x: x*10 + d
    elif re.match(r"\[\*\d\]", button):
        d = int(button[2])
        return lambda x: x*d
    elif re.match(r"\[/\d\]", button):
        d = int(button[2])
        return lambda x: x//d
    elif re.match(r"\[\d->\d\]", button):
        a = button[1]
        b = button[-2]
        return lambda x: int(str(x).replace(a, b))
    elif button == "[bksp]":
        return lambda x: x//10
    elif button == "[oct]":
            return lambda x: int(oct(x)[2:])

# evaluate a series of lambda functions
def evalFuncs(funcs):
    display = 0
    for func in funcs:
        display = func(display)
    return display

with open("inputs/day5.txt") as f:
    buttons = f.readline().split(" ")
    funcs = list(map(btnToFunc, buttons))

# part 1: brute-force all three-button combinations
found = {}
prev = [[]]
for i in range(4):
    newpaths = []
    for path in prev:
        for func in funcs:
            newpath = path + [func]
            newpaths.append(newpath)
            found[evalFuncs(path)] = path   # overwrite the previous value in case of multiple paths, since they didn't ask for the *shortest* route
    prev = newpaths

part1 = sum(found.keys())
print("part 1:", part1)

# part 2: find all reachable values that fit in 4 digits
reachable = set(found.keys())
foundLast = set(reachable) # all the numbers we were able to find last time
while len(foundLast) > 0:
    new = set()
    for num in foundLast:   # only check the new numbers, saves computation
        for func in funcs:
            next = func(num)
            if next >= 1e4: continue    # if it's too high: pretend this doesn't exist
            if next not in reachable:
                # found a new number
                reachable.add(next)
                new.add(next)
    foundLast = new

part2 = sum(reachable)
print("part2:", part2)