with open("input/02.txt") as f:
    program = f.read().strip()

wp = "roygbv"

# Distance between each waypoint
dist = {}
for i in range(len(wp)):
    dist[wp[i]] = {}
    for j in range(len(wp)):
        dist[wp[i]][wp[(i+j+1)%len(wp)]] = j + 1

ans = 0
pc = 0
for c in program:
    d = dist[wp[pc%len(wp)]][c]
    ans += d
    pc += d
print(ans)

# How many are left of each instruction
ins = {}
for c in program:
    if c in ins:
        ins[c] += 1
    else:
        ins[c] = 1

# Try to go as far as possible each step by looping backwards in wp and see if the instruction is available
ans2 = 0
pc = 0
for _ in range(len(program)):
    a = wp[pc%len(wp)]
    for i in range(len(wp)-1):
        b = wp[(pc-i)%len(wp)]
        if b in ins and ins[b] > 0:
            ins[b] -= 1
            ans2 += dist[a][b]
            pc += len(wp) - i
            break
print(ans2)
