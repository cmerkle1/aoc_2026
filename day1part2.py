from collections import Counter

with open("day1.txt", "r") as file:
    lines = file.read().split()

counts = Counter(lines)

nums = []

for number in range(1, 4):
    least_common = min(counts, key=counts.get)
    nums.append(least_common)
    counts.pop(least_common)

product = 1
for i in nums:
    product *= int(i)
print(product)
