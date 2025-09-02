n = int(input("Enter a number: "))
def cubed_sum(n):
    temp = n
    sum = 0
    while temp!=0:
        rem = temp % 10
        sum+= rem**len(str(n))
        temp//=10
    return sum
def is_arm(n):
    return n == cubed_sum(n)
print(is_arm(n))
