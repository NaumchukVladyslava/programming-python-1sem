print("Naumchuk Vladyslava, IT-31")

class Wallet:
    def __init__(self, owner):
        self.owner = owner
        print(f"Wallet of {self.owner} created")

    def __del__(self):
        print(f"wallet of {self.owner} deleted")


print("\nTest 1:")

wallet = Wallet("Vladyslava")
del wallet

print("\nTest 2:")

wallet = Wallet("Vladyslava")
other = wallet

del wallet
print("After deleting wallet")

del other
print("After deleting other")

print("\nTest 3:")

wallet = Wallet("Vladyslava")
print("End of program")