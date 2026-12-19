# from parent import parent
# class child(parent):
#     def show(self):
#         super().show1
#         print("I am child")

# a=child()
# a.show()
# a.show1()

# method overloading(will show error for 3 variables as it has more var and add was called after it)
# def add(a,b):
#     print(a+b)

# def add(a,b,c):
#     print(a+b+c)

# add(10,20)

def add(a,b):
    print(a+b)
add(10, 20)

def add(a,b,c):
    print(a+b+c)

add(10, 20, 30)

