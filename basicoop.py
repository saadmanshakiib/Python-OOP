class Student:
    def __init__(self):
        self.name = "Sadman"
        self.age = 23

    def printName(self):
        return self.name

    def greet(self):
        return "Hello "+ self.name



print(f"Welcome to python OOP")
s1 = Student()
print(f"Name : {s1.name}")
print(f"Age : {s1.age}")
print(s1.greet())