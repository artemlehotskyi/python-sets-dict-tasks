n, m = map(int, input().split())

irina = set()
for _ in range(n):
    irina.add(int(input()))

igor = set()
for _ in range(m):
    igor.add(int(input()))

common = sorted(irina & igor)
only_irina = sorted(irina - igor)
only_igor = sorted(igor - irina)

print(len(common), *common)
print(len(only_irina), *only_irina)
print(len(only_igor), *only_igor)
