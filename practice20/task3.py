print("Naumchuk Vladyslava, IT-31")


class Expense:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = amount

    def monthly_cost(self):
        return self.amount


class RecurringExpense(Expense):
    def __init__(self, date, category, amount, times_per_month):
        super().__init__(date, category, amount)
        self.times_per_month = times_per_month

    def monthly_cost(self):
        return self.amount * self.times_per_month


class SharedExpense(Expense):
    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)
        self.people = people

    def monthly_cost(self):
        return self.amount / self.people


def create_expenses():
    return [
        RecurringExpense("2026-10-01", "transport", 100, 2),
        RecurringExpense("2026-10-05", "coffee", 256, 4),

        SharedExpense("2026-10-06", "food", 1093, 2),
        SharedExpense("2026-10-06", "rent", 3500, 6)
    ]


if __name__ == "__main__":
    expenses = create_expenses()

    total = 0

    print("\nMonthly expenses:")

    for expense in expenses:
        cost = expense.monthly_cost()
        total += cost

        print(f"{expense.category}: {cost:.2f} UAH")

    print(f"\nTotal: {total:.2f} UAH")