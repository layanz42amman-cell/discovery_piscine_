#!/usr/bin/env python3
value1 = int(input("Enter your first number: "))

value2 = int(input("Enter your first number: "))
result=value1*value2
print(f"{value1} x {value2} = {result}")
if result>0:
    print("The result is positive.")
elif result<0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")