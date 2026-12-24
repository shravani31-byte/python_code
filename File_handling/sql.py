import sqlite3

conn=sqlite3.connect('python51.db')
print("Connection created")
cursor=conn.cursor()

cursor.execute("""
create table student(
    id integer primary key,
    name text not null,
    age integer check(age>=18)
    )"""
)
print("Table created!")