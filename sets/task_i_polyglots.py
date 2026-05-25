n = int(input())

all_lang = set()
common = None

for _ in range(n):
    m = int(input())
    langs = set()
    for _ in range(m):
        langs.add(input())
    all_lang |= langs
    if common is None:
        common = langs
    else:
        common &= langs

if common is None:
    common = set()

common_sorted = sorted(common)
all_sorted = sorted(all_lang)

print(len(common_sorted))
for lang in common_sorted:
    print(lang)

print(len(all_sorted))
for lang in all_sorted:
    print(lang)
