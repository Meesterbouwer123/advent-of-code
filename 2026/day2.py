
order = "roygbv"
with open("inputs/day2.txt") as f:
    program = f.readline().strip()

def run(program):
    total = 0
    last = 0
    for waypoint in program:
        id = order.find(waypoint)
        dist = (id - last) % len(order)
        if dist == 0: dist = len(order)
        total += dist
        last = id
    return total

print("part 1:", run(program))

# the longest program is just all the same types grouped together (dist 6 each) and all blocks ordered in a specific order
# this is the optimal order:
sortorder = "rvbgyo"
rearranged = "".join(sorted(program, key =sortorder.index))

print("part 2:", run(rearranged))