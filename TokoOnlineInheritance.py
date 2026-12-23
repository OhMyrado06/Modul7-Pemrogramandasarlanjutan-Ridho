class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_product(self):
        print(f"Product: {self.name}, Price: {self.price}")

class Electronic(Product):
    def __init__(self, name, price, warranty):
        super().__init__(name, price)
        self.warranty = warranty

    def display_product(self):
        super().display_product()
        print(f"Warranty: {self.warranty} years")

class Clothing(Product):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size

    def display_product(self):
        super().display_product()
        print(f"Size: {self.size}")

# Contoh Penggunaan
laptop = Electronic("Laptop", 1500, 2)
laptop.display_product()

shirt = Clothing("T-shirt", 20, "M")
shirt.display_product()
