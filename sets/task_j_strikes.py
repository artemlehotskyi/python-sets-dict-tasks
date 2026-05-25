n, k = map(int, input().split())

strike_days = set()
for _ in range(k):
    a, b = map(int, input().split())
    day = a
    while day <= n:
        strike_days.add(day)
        day += b

count = 0
for d in strike_days:
    weekday = (d - 1) % 7
    if weekday < 5:
        count += 1

print(count)
