class Account:

    def __init__(self, account_number, owner, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.account_number = account_number
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self._balance:
            raise ValueError("Insufficient funds")

        self._balance -= amount


class SavingsAccount(Account):

    def __init__(
        self,
        account_number,
        owner,
        balance=0,
        interest_rate=0.04
    ):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        self._balance += self._balance * self.interest_rate


class CurrentAccount(Account):

    def __init__(
        self,
        account_number,
        owner,
        balance=0,
        overdraft_limit=10000
    ):
        super().__init__(account_number, owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self._balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")

        self._balance -= amount


class Customer:

    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)


class Bank:

    def __init__(self, name):
        self.name = name
        self.customers = []
        self.accounts = []

    def add_customer(self, customer):
        self.customers.append(customer)

    def add_account(self, account):
        self.accounts.append(account)

    def find_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account

        raise ValueError("Account not found")

    def transfer(self, from_account, to_account, amount):
        from_account.withdraw(amount)
        to_account.deposit(amount)

ac1= Account(100,"Yoga",1000)
ac2=Account(100,"Nanda",2000)

ac1.deposit(1000)
ac1.withdraw(234)
ac1.balance

print(ac1)


