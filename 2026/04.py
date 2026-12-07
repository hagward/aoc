with open("input/04.txt") as f:
    lines = f.read().splitlines()

colors = "roygbv"

def solve(substr, s):
    if impossible(substr, s):
        return 9999999
    if check(substr, s):
        return len(substr)
    return min([solve(substr + c, s) for c in colors])

def impossible(substr, s):
    if len(substr) > len(s):
        return True
    for i in range(len(substr)):
        if s[i] != "?" and s[i] != substr[i]:
            return True
    return False

def check(substr, s):
    if len(substr) == 0:
        return False
    for i in range(len(s)):
        if s[i] == "?":
            continue
        if substr[i % len(substr)] != s[i]:
            return False
    return True

ans = sum([solve("", line) for line in lines])

print(ans)
