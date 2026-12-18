class BankingSystem():
    def __init__(self):
        self.__name=""
        self.__balance=0
        self.__acc_no=0
        self.__pin=0

    def openBankAccount(self):
        self.__name=input("Enter the user name:")
        self.__pin=int(input("Enter the pin:"))
        self.__acc_no=int(input("Enter the account no:"))

        amount=float(input("Enter Deposit amount:"))
        if amount>=500:
            self.__balance=amount-500
            print("Account opened successfully!")
            print("Rs.500 deducted as account opening charge")
            print("Balance:", self.__balance)
        else:
            print("Minimum deposit should be Rs.500")

    def deposit(self):
        a = int(input("Enter Account Number: "))
        p = int(input("Enter PIN: "))

        if a == self.__accno and p == self.__pin:
            amount = float(input("Enter Deposit Amount: "))

            if amount > 0:
                self.__balance += amount
                print("Deposit Successful")
                print("Balance:", self.__balance)
            else:
                print("Amount should be greater than zero")
        else:
            print("Invalid Credentials")

    def withdraw(self):
        a = int(input("Enter Account Number: "))
        p = int(input("Enter PIN: "))

        if a == self.__acc_no and p == self.__pin:
            amount = float(input("Enter Withdrawal Amount: "))

            if amount > 0 and self.__balance - amount >= 200:
                self.__balance -= amount
                print("Withdrawal Successful")
                print("Balance:", self.__balance)
            else:
                print("Minimum balance of Rs.200 required")
        else:
            print("Invalid Credentials")    

    def login(self):
        a = int(input("Enter Account Number: "))
        p = int(input("Enter PIN: "))

        if a == self.__accno and p == self.__pin:
            print("Login Successful")
            print("Name:", self.__name)
            print("Balance:", self.__balance)
        else:
            print("Invalid Credentials")


b = BankingSystem()
while True:
    print("\n1. Open Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Login")
    print("5. Exit")

    ch = int(input("Enter Choice: "))

    if ch == 1:
        b.openBankAccount()
    elif ch == 2:
        b.deposit()
    elif ch == 3:
        b.withdraw()
    elif ch == 4:
        b.login()
    elif ch == 5:
        break
    else:
        print("Invalid Choice")