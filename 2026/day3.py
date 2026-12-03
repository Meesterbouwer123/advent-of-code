with open("inputs/day3.txt") as f:
    data = """#.###
.##.#
##.##
.#.#.
.##.#
"""
    grid = list(map(lambda line: [c=='#' for c in line.strip()], f.readlines()))
#print(grid)

height = len(grid)
width = len(grid[0])

part1 = 0
part2 = 0
for y in range(height):
    for x in range(width):
        # if there isn't a tree here it can't be part of a grid
        if not grid[y][x]: continue

        # part 1: without rotations
        for l in range(1, min(height-y,width-x)):
            if grid[y+l][x] and grid[y][x+l] and grid[y+l][x+l]:
                part1 += 1

        # part 2: with rotations
        for yoff in range(height-y):
            for xoff in range(1,width-x):
                # bounds check
                # it's probably possible to handle this in the range check like in part 1
                # but since this is basically vector calculus i keep it in a seperate if statement
                if y+xoff < 0 or y+xoff >= height or x-yoff < 0 or x-yoff >= width or \
                    y+xoff+yoff >= height or x+xoff-yoff < 0 or x+xoff-yoff >= width:
                    continue
                if grid[y+yoff][x+xoff] and grid[y+xoff][x-yoff] and grid[y+xoff+yoff][x+xoff-yoff]:
                    #print(x, y, xoff, yoff)
                    part2 += 1
print("part 1:", part1)
print("part 2:", part2)