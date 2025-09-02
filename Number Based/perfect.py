n = int(input("Enter a Number : "))
def is_perfect_num(n):
    sum =1
    for i in range(2, n):
        if n % i == 0:
            sum+=i
    return sum == n
print(is_perfect_num(n))



def is_perfect_num2(n):
    sum =1
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            sum+=i
            if i != n // i:   # avoid double-counting square roots
                sum += n // i
    return sum == n
print(is_perfect_num2(n))

    