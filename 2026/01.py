with open("input/01.txt") as f:
    lines = f.read().splitlines()

ans = {}
for line in lines:
    if line in ans:
        ans[line] += 1
    else:
        ans[line] = 1
s = sorted(ans, key=ans.get, reverse=True)
print(int(s[0]) * int(s[1]) * int(s[2]))
print(int(s[-1]) * int(s[-2]) * int(s[-3]))
