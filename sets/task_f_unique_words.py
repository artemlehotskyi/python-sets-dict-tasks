with open("input.txt", encoding="utf-8") as f:
    text = f.read()

words = set(text.split())
print(len(words))
