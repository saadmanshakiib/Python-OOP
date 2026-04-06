class Person:

    def __init__(self,name,age):
        self.name = name 
        self.__age = age

    def setName(self,name):
        self.name = name

    def setAge(self,age):
        self.__age = age

    def info(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.__age}")


print("Welcome to Encapsulation")
p = Person("Sadman",22)
p.info()
