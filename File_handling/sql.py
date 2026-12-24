import sqlite3

conn=sqlite3.connect('python51.db')
print("Connection created")
cursor=conn.cursor()

cursor.execute("""
create table if not exists student(
    id integer primary key,
    name text not null,
    age integer check(age>=18)
    )"""

)
print("Table created!")
id=int(input("Enter the Id:"))
name=input("Enter the name:")
age=int(input("Enter your age"))
#insert 
cursor.execute(f"insert into student(id, name, age ) values(?,?,?)",(id, name, age))
conn.commit()
print("data added successfully")

#delete the data
cursor.execute("""delete from student where id=23""")
conn.commit()

#update the data
cursor.execute("""update student set age=20 """)
conn.commit()

#fetch the data
cursor.execute("SELECT * FROM student where id =1 ")
value=cursor.fetchone()
data=cursor.fetchall()
print(value)
print(data)

#operator 
