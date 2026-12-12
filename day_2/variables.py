"""Explore types, name lengths and converting console input to an integer."""

first_name = "Isaiah"
last_name = "Henry"
length_comparison = len(first_name) > len(last_name)
full_name = first_name + " " + last_name
country = input("Country: ")
age = int(input("Age: "))
year = 2026
is_married = False
is_true = True
is_light_on = True

print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

print(len(first_name))
print(len(last_name))
print(country)
print(age)
print(length_comparison)
