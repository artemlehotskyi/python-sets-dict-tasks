n = int(input())

dict_stress = {}
for _ in range(n):
    word = input()
    key = word.lower()
    if key not in dict_stress:
        dict_stress[key] = set()
    dict_stress[key].add(word)

text = input().split()
errors = 0

for word in text:
    key = word.lower()
    if key in dict_stress:
        if word not in dict_stress[key]:
            errors += 1
    else:
        upper_count = 0
        for ch in word:
            if ch.isupper():
                upper_count += 1
        if upper_count != 1:
            errors += 1

print(errors)
