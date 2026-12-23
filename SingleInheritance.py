class Animal:
    def move(self):
        print("Animal is moving")

class Bird(Animal):
    def fly(self):
        print("Bird is flying")

bird = Bird()
bird.move()  # Output: Animal is moving
bird.fly()   # Output: Bird is flying
