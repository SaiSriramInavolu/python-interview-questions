n = int(input("Enter a number: "))
def fibonacci(n):
    if n <= 0:
       return "Not Possible"
    a, b =0 , 1
    for i in range(1,n+1):
        print(a,end =" ")
        temp=a
        a = b
        b +=temp
fibonacci(n)