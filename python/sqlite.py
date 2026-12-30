#import the library
import sqlite3

#create a database connection
conn=sqlite3.connect('sqlite.db')

#create a cursor
cursor=conn.cursor()

#query lala
cursor.execute("""
 table if not exists student(
id integer primary key,
name text not null,
age integer check(age>=18)
)
""")


conn.execute("""
    insert into student (name,id,age) values ("meow",1,21),("itzy",3,44),("midzy",4,19)
"""
)
print("values added")

# # to save the values in table
conn.commit()

# #fetch the data
values=cursor.execute("""
select * from student where
""")

# #fetches one value i.e first value
data=cursor.fetchone()
print(data)

# #fetches the remaining values
data=cursor.fetchall()
print(data)

# # deleting the value from table
cursor.execute("""
delete from student where id=1
""")
conn.commit()


#update the table 
cursor.execute("""
update student set age=26
where id =4
 """)
conn.commit()