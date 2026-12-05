print("Naumchuk Vladyslava, IT-31")

class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__balance:
            raise ValueError("Not enough money")

        self.__balance -= amount


wallet = Wallet("Vladyslava Naumchuk", 1500)

wallet.deposit(500)
wallet.withdraw(200)

print("Balance:", wallet._Wallet__balance)

try:
    print(wallet.__balance)
except AttributeError as error:
    print("Error:", error)

print("Access through name mangling:", wallet._Wallet__balance)