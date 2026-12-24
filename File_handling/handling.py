# creating file
# f=open("demo.txt","x")
# print(f,"file created!")

# creates file in folder
# f=open("File_handling/demo.txt","x")
# print(f,"file created!")


# f=open("File_handling/demo.txt","w")
# f.write("Hello first line written!")
#to write data in file use keyword write() it override previous data so use append mode

# f=open("File_handling/demo.txt","a")
# f.write("\nTrying to append data on next line")
# append adds data to existing

# f=open("File_handling/demo.txt","r")
# print(f.read())
#  reads the document

# f=open("File_handling/demo.txt","r")
# print(f.readlines())
# # can't write anyting in read mode

# f.close()
# print(f.read())



# with open("File_handling/demo.txt", 'r+')as f:
#     print(f.read())
#     print(f.write("\n good to see you!"))
#     print(f.readlines())
#     # can't use read and readlines together and 

import csv
  

def add():
    id=int(input("Enter employee ID"))
    name=input("Enter your name:")
    salary=int(input("Enter your Salary:"))
    designation=input("Enter Designation:")

    with open("File_handling/empdata.csv","a", newline="")as f:
        writer=csv.writer(f)
        writer.writerow([id, name, salary, designation])


    print("Record added!")

def read():
    with open("File_handling/empdata.csv","r")as f:
        reader=csv.reader(f)

        for row in reader:
            print(row)



while True:
    print("1.add")
    print("2.read")
    choice=int(input("Enter your choice"))
    if choice==1:
        add()
    elif choice==2:
        read()
    else:
        break
