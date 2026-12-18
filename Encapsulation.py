
class loginSystem():
    def __init__(self, name, password):
        self.name=name
        self.__password=password

    def getOTP(self):
             import random
             import time
             number = random.randint(1000,9999)
             print(number)
             start = time.time()
             otp = int(input("Enter the OTP: "))
             end = time.time()
             if end - start > 10:
                print("Time's up! Cannot enter OTP")
             elif otp == number:
                print("Valid OTP")
             else:
                print("Invalid OTP")

    def login(self):
        name=input("Enter your user name:") 
        password=int(input("Enter the password:"))
        count=0
        while count<3:
            if self.name == name and self.__password == password:
                print("valid credential")
                return
            else :
                count+=1
                print(f"Invalid credential count remaining : {3-count}")
                if count < 3:
                    name = input("Enter username: ")
                    password = int(input("Enter password: "))


        choice=input("Do you want otp(y/n):")
        if choice.lower()=="y":
            self.getOTP()
        else:
            print("no problem")
                    
            

    def setpwd(self):
            count=0
            oldpass=int(input("Enter old pass:"))
            if oldpass==self.__password:
                newpass=input("Enter new pwd:")
                self.__password=newpass
                print("pwd updated!")

            else:
                 print("Invalid credential")
            
           

#obj
s1=loginSystem("sawu", 1234)
s1.login()
#s1.setpwd()
#s1.login(input("Enter your user name:"), int(input("Enter the password:")))