class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_value(self):
        return self.price * self.quantity

    def restock(self, amount):
        if amount > 0:
            self.quantity += amount
            print(f"Added {amount} {self.name}. Now: {self.quantity}")
        else:
            print("Error: Cannot add negative amount")

    def sell(self, amount):
        if amount <= 0:
            print("Error: Cannot sell negative amount")
        elif amount > self.quantity:
            print(f"Error: Not enough stock! Only {self.quantity} available")
        else:
            self.quantity -= amount
            print(f"Sold {amount} {self.name}. Remaining: {self.quantity}")

laptop = Item("Laptop", 50000, 10)
print(f"Total value: {laptop.total_value()}")

laptop.sell(3)
laptop.sell(20)
laptop.restock(5)
print(f"Remaining: {laptop.quantity}")