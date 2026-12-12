# Read the dimensions as floats and round each result for display.

# triangle area
triangle_height = float(input("What's the height of the triangle: "))
triangle_base = float(input("What's the base of the triangle: "))

triangle_area = triangle_base / 2 * triangle_height

# triangle perimeter
side_a = float(input("length of side a: "))
side_b = float(input("length of side b: "))
side_c = float(input("length of side c: "))

triangle_perimeter = side_a + side_b + side_c

# rectangle area and perimeter
rectangle_width = float(input("rectangle width: "))
rectangle_length = float(input("rectangle length: "))

rectangle_area = rectangle_width * rectangle_length
rectangle_perimeter = 2 * (rectangle_length + rectangle_width)

# circle area and circumference
radius = float(input("Radius: "))
pi = 3.14

circle_area = pi * radius**2
circle_circumference = 2 * pi * radius

# show outputs
print("Triangle area: ", round(triangle_area, 2))
print("Triangle perimeter: ", round(triangle_perimeter, 2))
print("Rectangle area: ", round(rectangle_area, 2))
print("Rectangle perimeter: ", round(rectangle_perimeter, 2))
print("Circle area: ", round(circle_area, 2))
print("Circle circumference: ", round(circle_circumference, 2))
