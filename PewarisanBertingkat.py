class Animal:
    def move(self):
        print("Animal is moving")

class Bird(Animal):
    def fly(self):
        print("Bird is flying")

class Penguin(Bird):
    def swim(self):
        print("Penguin is swimming")

penguin = Penguin()
penguin.move()  # Output: Animal is moving
penguin.fly()   # Output: Bird is flying
penguin.swim()  # Output: Penguin is swimming
