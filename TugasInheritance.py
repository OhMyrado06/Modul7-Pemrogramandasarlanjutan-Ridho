class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_info(self):
        print(f"Product: {self.name}, Price: {self.price}")

class Book(Product):
    def __init__(self, name, price, author):
        super().__init__(name, price)
        self.author = author

    def display_info(self):
        super().display_info()
        print(f"Author: {self.author}")

class Laptop(Product):
    def __init__(self, name, price, brand, specs):
        super().__init__(name, price)
        self.brand = brand
        self.specs = specs

    def display_info(self):
        super().display_info()
        print(f"Brand: {self.brand}, Specs: {self.specs}")

# Contoh penggunaan
book = Book("Literasi Teknologi & Informasi", 100000, "Adi Muhamad Muhsidi")
laptop = Laptop("MacBook Pro", 15000000, "Apple", "16GB RAM, 512GB SSD")

book.display_info()
laptop.display_info()
