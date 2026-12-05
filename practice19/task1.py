print("Naumchuk Vladyslava, IT-31")

class Wallet:
    def __init__(self, owner, balance):
        if not owner.strip():
            raise ValueError("Owner cannot be empty")

        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner.strip()
        self.balance = round(balance, 2)


try:
    wallet = Wallet("Vladyslava Naumchuk", 1500.567)
    print("Created:", wallet.owner, wallet.balance)

except ValueError as error:
    print("Error:", error)


try:
    wallet = Wallet("", 100)
    print("Created:", wallet.owner, wallet.balance)

except ValueError as error:
    print("Error:", error)


try:
    wallet = Wallet("Vladyslava Naumchuk", -50)
    print("Created:", wallet.owner, wallet.balance)

except ValueError as error:
    print("Error:", error)