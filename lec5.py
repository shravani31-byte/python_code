#for loop
# for x in range(1,10):
#     print(x)

# for x in range(1,21):
#     if x==13:
#         continue    #to skip and break to end code
#     else:
#         print(x)

# for n in range(1,20):
#     print(n**2)

# nested loops

# for x in range(1,4):
#    for y in range(1,10):
#       print(y,end="")
#    print(x)

#list,set,tuple
# fruits=["apple","banana","mango","coconut"]
# print(fruits[::-1])
# for fruit in fruits:
#     print(fruit)

# print(dir(fruits))
# print("pineapple" in fruits)

#2D collection in python
#printing telipad
# numpad=((1,2,3),
#         (4,5,6),
#         (7,8,9),
#         (0,"#","*"))

# for row in numpad:
#      for num in row:
       
#            print(num, end=" ")

#dictionary 
# capitals = {"USA":"Washington D.C",
#             "India":"New Delhi",
#             "China":"Bejing",
#             "Russia":"Moscow"}

# print(capitals.get("India"))

# if capitals.get("China"):
#   print("That capital exists")
# else:
#   print("That capital doesn't exist")

# capitals.update({"Germany":"serlin"})
# capitals.update({"USA":"Detroit"})
# capitals.popitem()
# capitals.clear()
# keys=capitals.keys()
# for key in capitals.keys():
#     print(key)

# values =capitals.values()
# print(values)

# item =capitals.item()
# for key,value in capitals.item():
#     print(f"{key}:{value}")
# # print(items)


for x in range(1,10):
    for i in range(1,10):
     print(f"{x*i}")



