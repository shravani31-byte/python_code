import csv
# with open("ops.csv",'a') as f:
#     write=csv.writer(f)#creation of object for csv to write into file
#     #Adds single row
#     # write.writerow(['id','name','age'])
#     # write.writerows([[1,"Amrita",20],[2,"Meow",22]])
#     write.writerows([
#         [3,"Ram",33],
#         [4,"Lala",44]
#     ])
#for reading the file
# with open("ops.csv",'r') as f:
#     data=csv.DictReader(f)#makes dictionary of csv file
#     print(data)
#     for i in data:
#         #prints each row
#         #print(i)
#         print(f"Name : {i.get('name')} \n Age : {i['age']}")
with open("ops.csv",'a+') as f:
    data=csv.DictReader(f)#makes dictionary of csv file
    # writer=csv.writer(f)
    for i in data:
        if (i.get('name')).lower() == 'ram':
            f.write(i.get('name')="Sham")

