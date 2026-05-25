import sys

counts = {}
for line in sys.stdin:
    for word in line.split():
        counts[word] = counts.get(word, 0) + 1

best = None
for word in sorted(counts):
    if best is None or counts[word] > counts[best]:
        best = word

print(best)
