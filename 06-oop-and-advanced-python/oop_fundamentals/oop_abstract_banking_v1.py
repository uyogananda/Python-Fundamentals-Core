from abc import ABC , abstractmethod

class BankAccount(ABC):
    def __init__(self,owner,balance):
        self.owner=owner
        self.__balance=balance
    def deposit(self,amount):
        self.__balance+=amount
        print(f"You deposited amount is {amount} , Total balance after deposit {self.__balance} Rs")
    def withdraw(self,amount):
        if amount>self.__balance:
            print("Insufficient blance")
        else:
            self.__balance-=amount
        print(f"You withdraw amount is {amount} , Total balance after withdrawl {self.__balance} Rs")
    def Balance(self):
        return self.__balance
    @abstractmethod
    def interest(self):
        pass
class SavingsAccount(BankAccount):
    def interest(self):
        itr = self.Balance()*0.2
        print(itr)
print()

class CurrentAccount(BankAccount):
    def interest(self):
        itr = self.Balance()*0.3
        print(itr)
print()
class PremiumAccount(BankAccount):
    def interest(self):
        itr = self.Balance()*0.4
        print(itr)

s=SavingsAccount("Sun",20001)
c=CurrentAccount("Light",0)
p=PremiumAccount("Infinity",109)

s.deposit(100)
s.withdraw(201)
print("balance :" ,s.Balance())
s.interest()
print()

c.deposit(100)
c.withdraw(201)
print("balance :", c.Balance())
c.interest()
print()

p.deposit(100)
p.withdraw(201)
print("balance :" ,p.Balance())
p.interest()
print()