# ESDRELON, Keith Asher S.

from Tamayo import Expense


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        if isinstance(expense, Expense):
            self.expenses.append(expense)

    def getBy(self, value):
        target = str(value).lower()
        results = []
        for exp in self.expenses:
            if (
                str(exp.item).lower() == target
                or str(exp.category).lower() == target
                or str(exp.date).lower() == target
            ):
                results.append(exp)
        return results

    def getAll(self):
        return self.expenses

    def removeBy(self, value):
        target = str(value).lower()
        updated = []
        removed = False
        for exp in self.expenses:
            if (
                str(exp.item).lower() == target
                or str(exp.category).lower() == target
                or str(exp.date).lower() == target
            ):
                removed = True
            else:
                updated.append(exp)
        self.expenses = updated
        return removed

    def count(self):
        return len(self.expenses)