class Customer:
    def __init__(self, name):
        self.name = name
        self.accounts = []


class Account:
    def __init__(self, accountno, balance):
        self.accountno = accountno
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount cannot be negative or zero.")
            return False

        self._balance += amount
        print(f"{amount} deposited successfully.")
        print("Balance:", self._balance)
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return False

        if amount > self._balance:
            print("Insufficient Balance")
            return False

        self._balance -= amount
        print(f"{amount} withdrawal successful.")
        print("Current Balance:", self._balance)
        return True

    def check_balance(self):
        return self._balance


class SavingsAccount(Account):

    def interest(self, rate):
        interest_amount = self._balance * rate / 100
        self._balance += interest_amount
        print("Interest added:", interest_amount)


class CurrentAccount(Account):

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return False

        # Current account allows withdrawal without balance restriction
        self._balance -= amount
        print(f"{amount} withdrawal successful.")
        return True


class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def transfer(self, sender, receiver, amount):
        if sender.withdraw(amount):
            receiver.deposit(amount)
            print("Amount transferred successfully.")
        else:
            print("Transfer failed.")


# Creating objects

customer = Customer("Rahul")

bank = Bank("ABC Bank")

account1 = SavingsAccount("1001", 10000)
account2 = CurrentAccount("1002", 5000)

customer.accounts.append(account1)

bank.add_account(account1)
bank.add_account(account2)

bank.transfer(account1, account2, 2000)

print("Account 1 Balance:", account1.balance)
print("Account 2 Balance:", account2.balance)