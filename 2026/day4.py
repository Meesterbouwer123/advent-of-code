# my original approach was brute-forcing based on this function
# but i ran into the problem of duplicate lines, and a massive computation time
#
# def matches(pattern, code):
#     for i, c in enumerate(pattern):
#         if c != '?' and code[i % len(code)] != c:
#             return False
#     return True

def shortestCode(pattern):
    # brute-force the length (+1 because range() is exclusive on the end)
    for l in range(1,len(pattern)+1):
        # set constraints on each chatacter of the code
        code = [set() for _ in range(l)]
        for i, c in enumerate(pattern):
            if c != '?':
                code[i%l].add(c)

        # check for contradictions
        if (any(map(lambda x: len(x) > 1, code))): continue
        # print(code)
        # build the final code
        result = ''.join(list(map(lambda x: list(x)[0] if len(x) > 0 else 'r', code)))
        return result
    raise RuntimeError("Somehow there is no suitable pattern")

with open("inputs/day4.txt") as f:
    lines = f.readlines()
    patterns = list(map(lambda x: x.strip(), lines))

part1 = 0
for pattern in patterns:
    part1 += len(shortestCode(pattern))
print("part 1:", part1)

barcode = "".join(patterns)
part2 = len(shortestCode(barcode))
print("part 2:", part2)