class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

cart = [
    Item("Olma", 5000),
    Item("Banan", 10000)
]

total = sum(i.price for i in cart)
print(total)
