#!/usr/bin/env python3
count = 0

while count < 11:
    print("Table of", count, "=", end=" ")

    num = 0
    while num < 11:
        print(count * num, end=" ")
        num += 1

    print()
    count += 1
