from calculator import calculate_discount, calculator_total

assert calculator_total(10,3) == 30
assert calculator_total(5, 4) == 20
print("PASS: Calculator tests successful")
assert calculate_discount(100, 10) == 90
assert calculate_discount(200, 25) == 150

print("PASS: Discount tests successful")
