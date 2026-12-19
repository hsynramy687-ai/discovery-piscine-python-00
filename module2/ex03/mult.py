#!/usr/bin/env python3

first = int(input("Enter the first number:\n").strip())
second = int(input("Enter the second number:\n").strip())
result = first * second
print(f"{first} x {second} = {result}")
if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
