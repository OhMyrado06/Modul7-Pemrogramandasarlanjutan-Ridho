class Animal:
    def speak(self):
        print("Animal is speaking")

class Dog(Animal):
    pass

dog = Dog()
dog.speak()  # Output: Animal is speaking
