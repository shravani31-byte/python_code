principle=0
rate=0
time=0

while principle <= 0:
    principle=(float(input("Enter the principle amount:")))
    if principle <= 0:
        print("Principle can't be zero")

while rate <= 0:
     rate=float(input("Enter the rate at which the loan is taken:"))
     if rate <= 0:
        print("Rate can't be zero")

while time <= 0:
   time=float(input("Enter the time period in years for which loan is taken:"))
   if time <= 0:
        print("time can't be zero")

print("Calculating compound interest for given:")
print(f"Principle:{principle}")
print(f"Rate:{rate}")
print(f"Time:{time}")

Total=principle*(1+rate/100)*time
print(f"Total amount to pay is:{Total}")
compound_interest=Total-principle
print(f"Compound interset on them is:{compound_interest}")

