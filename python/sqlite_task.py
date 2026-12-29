#import
import sqlite3 

#create a connection
con=sqlite3.connect("sqlite_task.db")

#creation of cursor object
cursor=con.cursor()

#creation of product table
cursor.execute("""
create table if not exists product
(id integer primary key AUTOINCREMENT,
name varchar(100) not null,
price decimal(10,2) not null,
qty integer not null,
mfg date)""")


#insertion of values
cursor.execute("""
insert in product (name,price,qty,mfg,expiry)
values(?,?,?,?,?)
""",)