class Father:
    def __init__(self,name,age):
        self.skinColor = "Moderate"
        self.character = "Good"
        self.name = name
        self.age = age

class Son(Father):
    def __init__(self, name,age):
        super().__init__(name,age)
        self.hobby = "Cricket"
        self.age = age
    def printSonInfo(self):
        print(f"Son Name : {self.name}")
        print(f"Son Hobby : {self.hobby}")
        print(f"Son Age : {self.age}")


class Daughter(Father):
    hobby = "Dancing"
    isMarried = "No"

    def printDaughterInfo(self):
        print(self.hobby)
        print(self.isMarried)

    def __init__(self):
        pass

print("Welcome to Inheritence")
son1 = Son("sakib",22)

son1.printSonInfo()

daughter1 = Daughter()
daughter1.printDaughterInfo()