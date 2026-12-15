# Write a Boolean expression that checks that 'on' is not present in both 'dragon' and 'python'.

# Exercise 16 — Type conversion
# - Find the length of the string 'python'.
# - Convert the length to a float.
# - Convert that float to a string.
# - Print each value and its data type.
# Exercise 17 — Even numbers

# Write a program that accepts an integer from the user and checks whether it is even using an arithmetic operator and a comparison operator.

bool_check = "on" not in "dragon" and "on" not in "python"
print(bool_check)

length_of_python = len("python")
length_conversion = float(length_of_python)
string_conversion = str(length_conversion)

print(length_of_python, type(length_of_python))
print(length_conversion, type(length_conversion))
print(string_conversion, type(string_conversion))

integer_from_user = int(input("integer: "))

integer_type_check = integer_from_user % 2 == 0
print(integer_type_check)
