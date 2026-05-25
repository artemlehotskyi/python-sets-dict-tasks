seen = set()
for n in input().split():
    if n in seen:
        print("YES")
    else:
        print("NO")
        seen.add(n)
