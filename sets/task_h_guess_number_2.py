n = int(input())
candidates = set(range(1, n + 1))

while True:
    line = input()
    if line == "HELP":
        break
    nums = set(map(int, line.split()))
    yes_set = candidates & nums
    no_set = candidates - nums
    if len(yes_set) > len(no_set):
        print("YES")
        candidates = yes_set
    else:
        print("NO")
        candidates = no_set

print(*sorted(candidates))
