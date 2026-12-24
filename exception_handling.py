#for predefined message
# print("------")
# try:
#     print(10/0)
# except ZeroDivisionError as e:
#     print(e)

# print("------")

#for custom messsage
# print("------")
# try:
#     print(10/0)
# except ZeroDivisionError:
#     print(" Divide by zero error")

# print("------")

#for incorrect data type and forhandling error created while programing but are not defined if error is at first line it will be predicted not the second one as it follow order
# try:
#     ip=int(input("Enter your:"))
#     print(ip/0)
# except Exception as e:
#     print(e)

# try:
#     ip=int(input("Enter your:"))
#     print(ip/0)
# except ValueError:
#     print("Can't except other data type")
# except ZeroDivisionError:
#     print("Can't divide by zero")


# else block is used when no exception occured
# finally is executed even if there is exception or not
# try:
#     10/2
# except:
#     print("Something went wrong")
# else:
#     print("No exception occured")
# finally:
#     ("Executed even if there is exception or no exception")

# custom exception handle by raise
# create class(Exception)
# class PasswordNotMatch(Exception):
#     pass
# try:
#     if 1234==int(input("Enter your password")):
#         print("Password match")
#     else:
#         raise PasswordNotMatch("Password not match")
# except PasswordNotMatch as e:      
#     print(e)

class Insufficient_balance(Exception):
    pass
try:
    x=int(input("Enter the amount to withdraw:"))
    if x>0 and x<=1000:
        print("Amount withdrawn successfully, remaining balance", 1000-x) 
    else:
        raise Insufficient_balance("Not sufficient amount")
except Insufficient_balance as e:
    print(e)