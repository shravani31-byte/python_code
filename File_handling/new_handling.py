import csv
# with open("File_handling/empdata.csv","a", newline="")as f:
#         writer=csv.writer(f)
#         writer.writerow(['id', 'name', 'salary', 'designation'])
#         writer.writerow([12,"sawu",2000,'developer'])

# with open("File_handling/empdata.csv","r+")as f:
#     data=csv.DictReader(f)
#     print(data)

#     for i in data:
#         # print(i.get('id'))
#         pass

    
#     if i['name']=="sawu":
#         print(i['name'), i.get('id'))

with open('empdata.csv','r')as f:
    all_stud=[]
    data=csv.DictReader(f)
    for i in data:
        if i['name']=='ram':
            i['name']='radhika'
        all_stud.append(i)
    print(all_stud)


with open('empdata.csv','w', newline=' ')as f:
    colnames=['id', 'name', 'age']
    w=csv.DictWriter(f,fieldnames=colnames)




    

