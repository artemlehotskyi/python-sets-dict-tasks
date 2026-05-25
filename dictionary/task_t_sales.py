import sys

sales = {}
for line in sys.stdin:
    parts = line.split()
    if not parts:
        continue
    buyer, item, qty = parts[0], parts[1], int(parts[2])
    if buyer not in sales:
        sales[buyer] = {}
    sales[buyer][item] = sales[buyer].get(item, 0) + qty

for buyer in sorted(sales):
    print(buyer + ":")
    for item in sorted(sales[buyer]):
        print(item, sales[buyer][item])
