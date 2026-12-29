import datetime as d
#fetches the current time stamp
today=d.datetime.now() #returns current date and time
print(today)
print(today.date()) #prints data
print(today.year) #prints year
print(today.month)
print(today.day)

#string formatting to the dates
print(today.strftime("%d-%b-%y"))
print(today.strftime("%d-%B-%y"))
print(today.strftime("%d-%m-%y"))
#used for calculating expirty date,find duration,

#timedelta() :- adds and substracts the data


#age calculater
# birth_year=int(input("Enter ur birth year"))
# current_age=today.year-birth_year #d.datetime.now().year-birth_year
# print("Your current age is:-",current_age)

#finding expiery mfg->01
expiry_date=d.date(2026,12,1)+d.timedelta(days=36)
print(expiry_date.strftime("%d %b %y"))
