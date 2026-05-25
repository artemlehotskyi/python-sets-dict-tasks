import sys

votes = {}
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    name, n = line.rsplit(" ", 1)
    votes[name] = votes.get(name, 0) + int(n)

for name in sorted(votes):
    print(name, votes[name])
