n = int(input())

files = {}
for _ in range(n):
    parts = input().split()
    name = parts[0]
    files[name] = set(parts[1:])

op_map = {"read": "R", "write": "W", "execute": "X"}

m = int(input())
for _ in range(m):
    op, fname = input().split()
    if op_map[op] in files[fname]:
        print("OK")
    else:
        print("Access denied")
