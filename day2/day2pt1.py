with open("data.txt", "r") as file:
    lines = file.read().strip()

num_list = []

for line in lines:
    if line == "r":
        num_list.append(1)
    elif line == "o":
        num_list.append(2)
    elif line == "y":
        num_list.append(3)
    elif line == "g":
        num_list.append(4)
    elif line == "b":
        num_list.append(5)
    else:
        num_list.append(6)

total_distance = 0
previous = 1

for num in num_list:
    if num > previous:
        total_distance += num - previous
    else:
        total_distance += (6 - previous) + num

    previous = num

print(total_distance)
