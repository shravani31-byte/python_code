# decorator gives more features to the particular fucn
def greet():
    print("Greetings?")

#creation of decorator
# def execute(func):
#     print("___________")
#     func()
#     print("___________")
# execute(greet)
# def decorator(func):
#     def wrapper():
#         print("Hiiiiii")
#         func()
#         print("Byee")
#     return wrapper

# op=decorator(greet)
# op()

# @decorator
# def xyz():
#     print("I am inside xyz function")

# xyz()
import time
#timer decorator
def calculate_time(func):
    def wrapper():

        start=time.time()
        func()
        end=time.time()
        print(f"Time taken :",end-start)
    return wrapper

@calculate_time
def sleep():
    time.sleep(5)
    print("task completed")
sleep()