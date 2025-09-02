n = int(input("Enter a Number : "))
def digit_sum(n):
    temp = n
    sum = 0
    while temp!=0:
        rem = temp % 10
        sum+= rem
        temp//=10
    return sum
print(digit_sum(n))
