class demo:
    def __init__(self, name, age, password):
        self.name=name
        self._age=age
        self.__password=password#private variable

    def getpwd(self):
        print(self.__password)

    def setpwd(self):
        newpass=input("Enter new pwd")
        self.__password=newpass
        print("pwd updated!")

    def __privatemethod(self):
        print("This is private method")

    def callPrivateMethod(self):
        return self.__privatemethod()

s1=demo("Shravani", 12,"sawu@123")
#print(s1.name, s1._age)
#print(s1.__privatemethod)
s1.callPrivateMethod()



