print("Naumchuk Vladyslava, IT-31")

class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    @classmethod
    def from_cents(cls, cents, currency="UAH"):
        money = cls(0, currency)
        money.cents = cents
        return money

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Different currencies")

        return Money.from_cents(
            self.cents + other.cents,
            self.currency
        )

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Different currencies")

        return Money.from_cents(
            self.cents - other.cents,
            self.currency
        )

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return Money.from_cents(
            round(self.cents * number),
            self.currency
        )

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.cents == other.cents
            and self.currency == other.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("Different currencies")

        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100:.2f}, {self.currency!r})"


a = Money(0.1)
b = Money(0.2)

print("Addition:", a + b)
print("Subtraction:", Money(100) - Money(85.5))
print("Multiplication:", Money(42.3) * 3)

print("Comparison:", Money(0.1) + Money(0.2) == Money(0.3))

print("Representation:", repr(Money(85.5)))

try:
    print(Money(10) + Money(10, "USD"))
except ValueError as error:
    print("Error:", error)