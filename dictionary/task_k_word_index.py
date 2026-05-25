with open("input.txt", encoding="utf-8") as f:
    text = f.read()

counts = {}
result = []
for word in text.split():
    result.append(str(counts.get(word, 0)))
    counts[word] = counts.get(word, 0) + 1

print(" ".join(result))
