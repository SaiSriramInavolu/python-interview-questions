# n = int(input("Enter a number : "))
ls = list(map(int, input("Enter a list of numbers : ").split())) #for a list of nums
def fact(num):
    if num<0:
        return False
    if num == 0 or num == 1:
        return 1
    result = 1
    for i in range(2,num+1):
         result*=i
    return result

#Same as above
# def fact_loop(num):
#     if num <0:
#         return "Not possible" 
#     if num == 1:
#         return 1
#     result =1
#     for i in range(1,num+1):
#         result*=i
#     return result

def is_strong(n):
    if n <= 0:
        return False
    sum = 0
    temp = n
    while temp!=0:
        sum+=fact(temp % 10)
        temp //= 10
    return sum == n

armstrongs = {val : is_strong(val) for val in ls if is_strong(val)}
# print(is_strong(n))
print(armstrongs)