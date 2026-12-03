import math
r = float(input("Enter the radius: "))
theta = float(input("Enter the angle: "))
area = (theta / 360) * math.pi * r * r
print("Area of sector:", area)
