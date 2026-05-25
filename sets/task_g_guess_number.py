n = int(input())
candidates = set(range(1, n + 1))

while True:
    line = input()
    if line == "HELP":
        break
    nums = set(map(int, line.split()))
    answer = input()
    if answer == "YES":
        candidates &= nums
    else:
        candidates -= nums

print(*sorted(candidates))
