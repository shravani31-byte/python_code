class Car:
    def __init__(self, fullname, color, brand):#default constructor if no parameters
        self.name=fullname
        print("Adding new car")
        self.color=color
        self.brand=brand
    def welcome(self):
        print("Welcome customers")

s1=Car(" E-class", "blue", "mercedes")
print(s1.color)
print(s1.brand)
print(s1.name)

s1.welcome()


  