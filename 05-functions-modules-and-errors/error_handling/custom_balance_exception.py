class InsufficientBalanceError(Exception):
    pass
class BankAccount:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,amount):
        money=int(input("Enter Amount to deposit :"))
        if not money.is_integer():
            raise KeyError("Enter Amount in integer")

        if money<100:
            raise ValueError("Money Should Be grater than 100/-")
        self.balance+=amount
        print("Amount Was Deposited Succesfully")
        print("Current Balance :",self.balance)
    def withdraw(self,amount):
        money=int(input("Enter Amount to Withdraw :"))
        if money<100:
            raise ValueError("Amount should be Grater than 100/-")
        if self.balance<money:
            raise InsufficientBalanceError("Insufficient Balance")
        self.balance-=amount
        print("Amount Withdraw Succesfull")
        print("Current Balance is ",self.balance)
    def show_balance(self):
        print("Current Balance :",self.balance)

accoont=BankAccount(1000)
accoont.show_balance()
try:
    accoont.deposit(100)
    accoont.withdraw(100)

except ValueError as e:
    print("Error:",e)
except InsufficientBalanceError as e:
    print("Error :",e)

finally:
    accoont.show_balance()