n =int(input("Enter a Numer : "))
def alpha_triangle_c(n):
    ch = 65 #ASCII value for 'A'
    for i in range(0,n):
        for j in range(i+1):
            print(chr(ch),end="")
            ch+=1
        print()
def alpha_triangle(n):
    for i in range(1,n+1):
        ch = 65
        for j in range(i):
            print(chr(ch), end ="")
            ch+=1
        print()

alpha_triangle(n)

print()

alpha_triangle_c(n)
