#!/usr/bin/env python3

numbers = [2, 8, 9, 48, 8, 22, -12, 2]

print(numbers)

new_list = []

for number in numbers:
    if number > 5:
        new_list.append(number + 2)

new_set = dict.fromkeys(new_list)

print("{" + ", ".join(map(str, new_set)) + "}")
