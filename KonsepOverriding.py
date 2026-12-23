class Animal:
    def sound(self):
        print("Hewan mengeluarkan suara")

class Dog(Animal):
    def sound(self):
        print("Anjing menggonggong")

# Objek dari kelas Dog
dog = Dog()
dog.sound()
