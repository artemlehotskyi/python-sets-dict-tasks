import sys

counts = {}
for line in sys.stdin:
    for word in line.split():
        counts[word] = counts.get(word, 0) + 1

items = [(-c, w) for w, c in counts.items()]
items.sort()

for _, word in items:
    print(word)
