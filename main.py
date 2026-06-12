def multiply_tuple(numbers):
    result = 1
    for x in numbers:
        result = result * x
    return result

# Example 1
tup1 = (4, 3, 2, 2, -1, 18)
print(f"Product of tup1: {multiply_tuple(tup1)}")

# Example 2
tup2 = (2, 4, 8, 8, 3, 2, 9)
print(f"Product of tup2: {multiply_tuple(tup2)}")
