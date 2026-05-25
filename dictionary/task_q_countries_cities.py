n = int(input())

city_country = {}
for _ in range(n):
    parts = input().split()
    country = parts[0]
    for city in parts[1:]:
        city_country[city] = country

m = int(input())
for _ in range(m):
    city = input()
    print(city_country[city])
