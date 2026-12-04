def matches(pattern, code):
    for i, c in enumerate(pattern):
        if c != '?' and code[i % len(code)] != c:
            return False
    return True

with open("inputs/day4.txt") as f:
    lines = f.readlines()
    patterns = list(map(lambda x: x.strip(), lines))
print(matches('?g??', 'gg'))
print(patterns)

matched = {}
codes = ['']
i = 0
while len(patterns) > 0:
    print(len(matched), len(patterns), i)
    # print(matched)
    i += 1
    newcodes = []
    for code in codes:
        for c in "roygbv":
            newcode = code + c
            newcodes.append(newcode)
            newpatterns = []
            for pattern in patterns:
                if matches(pattern, newcode):
                    if pattern in matched: 
                        matched[pattern] = (matched[pattern][0], matched[pattern][1] +1)
                    else:
                        matched[pattern] = (newcode, 1)
                    # print(pattern, newcode)
                else:
                    newpatterns.append(pattern)
            patterns = newpatterns
    codes = newcodes

part1 = 0
for k, (v,c) in matched.items():
    #print(k, len(v), v)
    if not matches(k, v): print("ERROR")
    part1 += c*len(v)

print(len(matched.items()), len(lines))
#part1 = sum(map(len, matched.values()))
print(part1)