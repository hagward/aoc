with open("input/04.txt") as f:
    lines = f.read().splitlines()

def solve(s):
    for i in range(1, len(s) + 1):
        chars = {k: set() for k in range(i)}
        found = True
        for j in range(len(s)):
            if s[j] != "?":
                chars[j % i].add(s[j])
                if len(chars[j % i]) > 1:
                    found = False
                    break
        if found:
            return i

p1 = sum([solve(line) for line in lines])
print(p1)

p2 = solve("".join(lines))
print(p2)
