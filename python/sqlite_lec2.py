import sqlite3

conn=sqlite3.connect("sqlite.db")
print("Connected sucessfully")

cursor=conn.cursor()

cursor.execute("""
create table if not exists department(
dept_id integer primary key AUTOINCREMENT,
dname varchar(20) not null,
loc varchar(20)
)
""")
cursor.execute("""
create table if not exists employee(
emp_id integer primary key AUTOINCREMENT,
ename varchar(20) not null,
designation varchar(20),
salary decimal(10,2),
dept_id integer,
foreign key(dept_id) references 
department(dept_id)
)
""")
print("table created")

# values ARE ADDED FROM SQLITE IDE
#join
# cursor.execute("""
# select ename,dname from employee e join department d
# on e.dept_id=d.dept_id
# """)

#returns answer in list
# data=cursor.fetchall()
# print(data)

#name,salary,location=pune
# cursor.execute("""
# select ename,salary,loc from employee e join department d
# on d.dept_id=e.dept_id where loc="PUNE"
# """)
# data=cursor.fetchall()
# print(data)

#name,montly sal,annual
cursor.execute("""
select ename,salary,(salary*12) as annual_salary from employee where salary>3000
""")
data=cursor.fetchall()
for i in data:
    print("Name Salary Annual Salary")
    print(i)