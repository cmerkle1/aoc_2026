from collections import Counter

with open("day1.txt", "r") as file:
    lines = file.read().split()

counts = Counter(lines)

nums = (counts.most_common(3))

product = 1

for i in nums:
    product *= int(i[0])
print(product)
