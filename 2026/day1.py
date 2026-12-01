import math
def argmax(data):
    return max(range(len(data)), key=data.__getitem__)
# argmin that ignores zero values
def argmin(data):
    return max(range(len(data)), key=(lambda i: -data[i] if data[i] != 0 else -math.inf))

with open("inputs/day1.txt") as f:
    data = list(map(int, f.readlines()))
counts = [0] * (max(data)+1)

for id in data:
    counts[id] += 1



part1 = 1
for i in range(3):
    best = argmax(counts)
    print(best, counts[best])
    part1 *= best
    counts[best] = 0
print("part 1:", part1)

part2 = 1
for i in range(3):
    best = argmin(counts)
    print(best, counts[best])
    part2 *= best
    counts[best] = 0
print("part 2:", part2)