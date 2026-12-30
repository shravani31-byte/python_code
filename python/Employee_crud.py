#add read operations
# emp name id sal design(except from user)
# expected 1,ram,500,tester and many more
class InvalidEmployeeCount(Exception):
    pass
try:
    n=int(input("Enter how many employees u have in ur company"))
    if n>0:
        pass
    else:
        raise InvalidEmployeeCount("Employee number cannot be negative or zero")
except Exception as e:
   print(e)
#for creation of file
with open("employee_details.csv",'a+') as f:
   #taking the details from the user
   for i in range (n):
    print("Enter details of employee 1")
    id=int(input("Enter the employee id"))
    name=input("Enter the employee name")
    sal=float(input("Enter the employee salary"))
    desig=input("Enter the employee salary")
    #writing into the csv file
    f.write(f"{id},{name},{sal},{desig}\n")
   #moves the file cursor or pointer to index 0
   f.seek(0)
   #Reads the whole file
   print(f.read())
   #"with" automatically closes the file