import sys

accounts = {}

for line in sys.stdin:
    parts = line.split()
    if not parts:
        continue

    cmd = parts[0]

    if cmd == "Exit":
        break

    elif cmd == "DEPOSIT":
        name, amount = parts[1], int(parts[2])
        accounts[name] = accounts.get(name, 0) + amount

    elif cmd == "WITHDRAW":
        name, amount = parts[1], int(parts[2])
        accounts[name] = accounts.get(name, 0) - amount

    elif cmd == "BALANCE":
        name = parts[1]
        if name in accounts:
            print(accounts[name])
        else:
            print("ERROR")

    elif cmd == "TRANSFER":
        name1, name2, amount = parts[1], parts[2], int(parts[3])
        accounts[name1] = accounts.get(name1, 0) - amount
        accounts[name2] = accounts.get(name2, 0) + amount

    elif cmd == "INCOME":
        p = int(parts[1])
        for name in accounts:
            if accounts[name] > 0:
                accounts[name] += accounts[name] * p // 100
