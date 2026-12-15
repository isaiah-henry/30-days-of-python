# Exercise 21 — Calculate weekly pay

# Request the number of hours worked and the hourly rate from the user. Calculate and display their weekly earnings.

# Exercise 22 — Calculate lifetime seconds

# Request the number of years a person has lived and calculate how many seconds they have lived, assuming 365 days per year.

# Exercise 23 — Display a numerical table

# Write Python code that produces the following table:

# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125

# Exercise 21
hours_worked = int(input("Hours worked: "))
hourly_rate = int(input("Hourly rate: "))

weekly_earnings = hours_worked * hourly_rate

print("Weekly earnings: ", weekly_earnings)


years_lived = int(input("Years lived: "))
year = 365
seconds_in_year = 60 * 60 * 24 * 365
seconds_lived = years_lived * seconds_in_year

print("Seconds lived: ", seconds_lived)

n = 1
print(n, n**0, n**1, n**2, n**3)

n = 2
print(n, n**0, n**1, n**2, n**3)

n = 3
print(n, n**0, n**1, n**2, n**3)

n = 4
print(n, n**0, n**1, n**2, n**3)

n = 5
print(n, n**0, n**1, n**2, n**3)
