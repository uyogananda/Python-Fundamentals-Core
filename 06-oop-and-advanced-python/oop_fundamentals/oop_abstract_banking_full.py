from abc import ABC, abstractmethod
from datetime import datetime


# ---------------- BASE ABSTRACT CLASS ---------------- #

class BankAccount(ABC):

    bank_name = "Future Vision Bank"

    total_accounts = 0

    def __init__(self, owner, balance, password):

        self.owner = owner
        self.__balance = balance
        self.__password = password
        self.transactions = []

        BankAccount.total_accounts += 1

        self.add_transaction("Account Created", balance)

    # ---------------- ENCAPSULATION ---------------- #

    def verify_password(self, password):

        return self.__password == password

    def get_balance(self, password):

        if self.verify_password(password):
            return self.__balance

        return "Wrong Password"

    # ---------------- TRANSACTION HISTORY ---------------- #

    def add_transaction(self, transaction_type, amount):

        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        self.transactions.append(
            f"{transaction_type} : ₹{amount} : {time}"
        )

    def show_transactions(self):

        print(f"\nTransaction History of {self.owner}")

        for i in self.transactions:
            print(i)

    # ---------------- DEPOSIT ---------------- #

    def deposit(self, amount):

        if amount <= 0:
            print("Invalid Deposit")
            return

        self.__balance += amount

        self.add_transaction("Deposit", amount)

        print(f"₹{amount} Deposited Successfully")

    # ---------------- WITHDRAW ---------------- #

    def withdraw(self, amount):

        if amount > self.__balance:
            print("Insufficient Balance")
            return

        self.__balance -= amount

        self.add_transaction("Withdraw", amount)

        print(f"₹{amount} Withdraw Successful")

    # ---------------- TRANSFER MONEY ---------------- #

    def transfer_money(self, other_account, amount):

        if amount > self.__balance:
            print("Transfer Failed")
            return

        self.__balance -= amount
        other_account.__balance += amount

        self.add_transaction(
            f"Transferred To {other_account.owner}",
            amount
        )

        other_account.add_transaction(
            f"Received From {self.owner}",
            amount
        )

        print("Transfer Successful")

    # ---------------- ABSTRACT METHOD ---------------- #

    @abstractmethod
    def calculate_interest(self):
        pass

    # ---------------- OPERATOR OVERLOADING ---------------- #

    def __add__(self, other):

        return self.__balance + other.__balance

    def __str__(self):

        return f"""
Owner : {self.owner}
Balance : ₹{self.__balance}
Bank : {BankAccount.bank_name}
"""


# ---------------- SAVINGS ACCOUNT ---------------- #

class SavingsAccount(BankAccount):

    interest_rate = 0.05

    def calculate_interest(self):

        interest = self.get_hidden_balance() * self.interest_rate

        print(f"Savings Interest : ₹{interest}")

    def get_hidden_balance(self):

        return self._BankAccount__balance


# ---------------- CURRENT ACCOUNT ---------------- #

class CurrentAccount(BankAccount):

    interest_rate = 0.02

    def calculate_interest(self):

        interest = self.get_hidden_balance() * self.interest_rate

        print(f"Current Interest : ₹{interest}")

    def get_hidden_balance(self):

        return self._BankAccount__balance


# ---------------- PREMIUM ACCOUNT ---------------- #

class PremiumAccount(BankAccount):

    interest_rate = 0.10

    cashback = 500

    def calculate_interest(self):

        interest = self.get_hidden_balance() * self.interest_rate

        print(f"Premium Interest : ₹{interest}")

    def premium_benefit(self):

        self.deposit(self.cashback)

        print("Premium Cashback Added")

    def get_hidden_balance(self):

        return self._BankAccount__balance


# ---------------- OBJECT CREATION ---------------- #

s1 = SavingsAccount("Yoga", 1000, "1234")

c1 = CurrentAccount("Hari", 2000, "5678")

p1 = PremiumAccount("Nari", 5000, "9999")


# ---------------- OPERATIONS ---------------- #

print(s1)

s1.deposit(500)

s1.withdraw(300)

s1.calculate_interest()

print()

print(c1)
c1.deposit(1000)

c1.transfer_money(s1, 500)

c1.calculate_interest()

print()

print(p1)
p1.premium_benefit()

p1.withdraw(1000)

p1.calculate_interest()

print()


# ---------------- OPERATOR OVERLOADING ---------------- #

total = s1 + c1

print("Combined Balance :", total)

print()


# ---------------- TRANSACTION HISTORY ---------------- #

s1.show_transactions()

print()

c1.show_transactions()

print()

p1.show_transactions()

print()


# ---------------- CLASS VARIABLE ---------------- #

print("Total Accounts :", BankAccount.total_accounts)