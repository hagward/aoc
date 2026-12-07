from collections import Counter

with open("input/01.txt") as f:
    lines = map(int, f.read().splitlines())

ans = Counter()
for line in lines:
    ans[line] += 1
ans = sorted(ans, key=ans.get)
print(ans[-1] * ans[-2] * ans[-3])
print(ans[0] * ans[1] * ans[2])
