with open("input/07.txt") as f:
    lines = f.read().splitlines()

nodes = {}
for line in lines:
    s = line.split()
    if s[2] == "at":
        nodes[s[0]] = ("at", list(map(int, s[3].split(","))))
    elif s[2] == "between":
        nodes[s[0]] = ("between", s[3], s[5])
    else:
        nodes[s[0]] = ("from", s[4], list(map(int, s[2].split(","))))

def solve(label):
    node = nodes[label]
    if node[0] == "at":
        return (node[1][0], node[1][1])
    elif node[0] == "from":
        (x, y) = solve(node[1])
        return (x + node[2][0], y + node[2][1])
    elif node[0] == "between":
        (x1, y1) = solve(node[1])
        (x2, y2) = solve(node[2])
        return (int((x1 + x2)/2), int((y1 + y2)/2))

ans = solve("SHOVEL")
print(f"{ans[0]},{ans[1]}")
