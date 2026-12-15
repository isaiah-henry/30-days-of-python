# Exercise 8: Calculate the slope, x-intercept and y-intercept of:
#
# y=2x-2
#

# Exercise 9: Calculate the slope and Euclidean distance between the points (2, 2) and (6, 10).
# Exercise 10: Compare the slopes calculated in exercises 8 and 9 using Python comparison operators.

# Exercise 11: Calculate the value of:

# y=x^2+6x+9


# Try different values of x and determine at which value of x, y becomes zero.
# Programming requirements
# - Use descriptive variable names.
# - Calculate results programmatically wherever applicable.
# - Clearly label your outputs.
# - Reuse previously calculated variables where appropriate.

# Todo list
# first going to get input from user for x
# then perform the operation
# then print results
# then substitute the value of x into the last operation

# to calculate intercepts equate y and x to 0 on 2 separate operations

# Slope
slope = 2

# y intercept
x = 0
y_intercept = 2 * x - 2

print("Y intercept: ", round(y_intercept, 2))

# x intercept
y = 0
x_intercept = y / 2 + 1

print("X intercept: ", round(x_intercept))
print("Slope: ", slope)

# (2,2) (6,10)
new_coordinates_slope = (10 - 2) / (6 - 2)
euclidean_distance = ((10 - 2) ** 2 + (6 - 2) ** 2) ** 0.5
print("Euclidean distance: ", round(euclidean_distance, 2))
print("New slope: ", round(new_coordinates_slope, 2))

# comparison of slopes
comparison_of_slopes = slope > new_coordinates_slope
print("Original slope is greater than new slope: ", comparison_of_slopes)

# solving quadratic
value_of_x = float(input("Value of x: "))
y = value_of_x**2 + 6 * value_of_x + 9
print(y)
