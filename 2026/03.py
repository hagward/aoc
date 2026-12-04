with open("input/03.txt") as f:
    grid = [list(line) for line in f.read().strip().split()]

#IN = """
######
######
######
######
######
#""".strip()
#
#lines = IN.split()
rows = len(grid)
cols = len(grid[0])
print(rows, 'x', cols)

ans = 0
for y1 in range(rows-1):
    for x1 in range(cols-1):
        if grid[y1][x1] == "#":
            for x2 in range(x1+1, cols):
                if grid[y1][x2] == "#":
                    y2 = y1 + x2 - x1
                    if y2 < rows and grid[y2][x1] == "#" and grid[y2][x2] == "#":
                        ans +=1
print(ans)
