# Exercise 18 — Floor division and comparison

# Check whether the floor division of 7 by 3 is equal to the integer-converted value of 2.7.

# Exercise 19 — Data type comparison

# Check whether the data type of '10' is equal to the data type of 10.

# Exercise 20 — Type conversion and equality

# Check whether converting '9.8' to an integer produces a value equal to 10.

floor_div_check = 7 // 3 == int(2.7)
print("Exercise 18: ", floor_div_check)

data_type_check = type("10") == type(10)
print("Exercise 19: ", data_type_check)

try:
    integer_conversion = int("9.8") == 10
except ValueError:
    print("Exercise 20: ValueError because '9.8' is not an integer string.")
else:
    print("Exercise 20: ", integer_conversion)
