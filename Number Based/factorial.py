num = int(input("Enter a Number : "))
def fact_loop(num):
    if num <0:
        return "Not possible" 
    if num == 1:
        return 1
    result =1
    for i in range(1,num+1):
        result*=i
    return result

def fact_rescurse(num):
    if num < 0:
        return "Not Possible"
    if num == 1 or num ==0:
        return 1
    if num > 1:
      return num * fact_rescurse(num-1) 
print(fact_rescurse(num))
print(fact_loop(num))

     