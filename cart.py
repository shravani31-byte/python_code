foods=[]
prices=[] 
total=0
while True:
    food=input("Enter the food you want to buy and q to quit ")
   
    if food == "q":
        break

    else:
        price=float(input("Enter the prices:"))
        foods.append(food)
        prices.append(price)

print("-------your cart--------")
for food in foods:
    print(food)
for price in prices:
        print(price)

