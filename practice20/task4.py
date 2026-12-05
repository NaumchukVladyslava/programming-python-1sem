print("Naumchuk Vladyslava, IT-31")

from task3 import Expense, create_expenses


class YearlyExpense(Expense):
    def monthly_cost(self):
        return self.amount / 12


expenses = create_expenses()

expenses.append(
    YearlyExpense("2026-01-01", "subscription", 1200)
)

total = 0

print("\nAll monthly expenses:")

for expense in expenses:
    cost = expense.monthly_cost()
    total += cost

    print(f"{expense.category}: {cost:.2f} UAH")

print(f"\nTotal: {total:.2f} UAH")