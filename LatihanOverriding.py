class Person:
    def greet(self):
        print("Hello!")

class Student(Person):
    def greet(self):
        print("Hello, I am a student!")

class Teacher(Person):
    def greet(self):
        print("Hello, I am a teacher!")

# Objek dari kelas Student dan Teacher
student = Student()
teacher = Teacher()

# Memanggil metode greet dari masing-masing objek
student.greet()
teacher.greet()
