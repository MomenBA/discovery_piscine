#!/usr/bin/env python

a = float(input("Give me the first number: "))
b = float(input("Give me the second number: "))

print("Thank you!")
print(f"{a:g} + {b:g} = {a + b:g}")
print(f"{a:g} - {b:g} = {a - b:g}")

if b != 0:
    print(f"{a:g} / {b:g} = {a / b:g}")
else:
    print("Cannot divide by zero.")

print(f"{a:g} * {b:g} = {a * b:g}")
