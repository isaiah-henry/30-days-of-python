"""Calculate area and circumference for a 30 m radius, then try another radius."""

pi = 3.14159
radius = 30
area_of_circle = pi * radius**2
circumference_of_circle = 2 * pi * radius
radius_from_user = int(input("Radius: "))
new_area = pi * radius_from_user**2

print("Area: ", round(area_of_circle, 2))
print("Circumference: ", round(circumference_of_circle, 2))
print("New area: ", round(new_area, 2))
