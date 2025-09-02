n = int(input("Enter a number : "))

def normal_triangle(n):
    print("Normal Pyramid!")
    for i in range(n):
        print("*"*(i))


def right_angle(n):
    print("Right Angle 1!")

    for i in range(n):
        print(" "*(n-i) + "*"*i)

def right_angle2(n):
    print("Right Angle 2!")
    for i in range(n):
        print(" "* n + "*"*(i))

def centroid_pyramid(n):
    print("Centroid Pyramid!")
    for i in range (1, n+1):
        print(" "*(n-i) + "*"*(2*i-1))


def reverse_centroid(n):
    print("Reverse Centroid Pyramid!")
    for i in range (n, 0, -1):
        print(" "*(n-i) + "*"*(2*i-1))

def diamond_pattern(n):
    print("Diamond Pattern Pyramid!")
    for i in range (1, n+1):
        print(" "*(n-i) + "*"*(2*i-1))  
    for i in range (n-1, 0, -1):
        print(" "*(n-i) + "*"*(2*i-1))


normal_triangle(n)

print()

right_angle(n)

print()

right_angle2(n)

print()

centroid_pyramid(n)

print()

reverse_centroid(n)

print()

diamond_pattern(n)

