class Bank():
    def __init__(self,balance, account_num):
        self.__balance = balance
        self.__account_num = account_num
    def debit(self,amount):
        if amount > self.__balance and amount <= 0:
            print("Transaction is Not Possible!")
        self.__balance-=amount
    def get_balance(self):
        print(f"Balance is {self.__balance} with Account Number {self.__account_num}")

bank = Bank(balance=1000, account_num=123456789)
bank.get_balance()
bank.debit(700)
bank.get_balance()
print(bank.__account_num) #Throws AttributeError

