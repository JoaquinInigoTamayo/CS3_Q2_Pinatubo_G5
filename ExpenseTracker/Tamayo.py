# Joaquin Iñigo L. Tamayo

class Expense:
    def __init__(self, price, amount, item, date, category):
        self.price = price
        self.amount = amount
        self.item = item
        self.date = date
        self.category = category

    def __str__(self):
        total = self.price * self.amount
        return (
            f"--Total Price: {total:.2f} PHP--\n"
            f"Item: {self.item}\n"
            f"Expense: {self.price} PHP\n"
            f"Quantity: {self.amount}\n"
            f"Category: {self.category}\n"
            f"Date of Transaction: {self.date}\n"
        )
