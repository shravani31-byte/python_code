from Gpay import Gpay
from cash import cash
from phonepay import phonepay

def payment(obj):
    obj.pay()

choice=int(input("\n 1.phonepay \n2.Gpay \n3.Cash \nEnter choice"))
if choice==1:
    payment(phonepay())

elif choice==2:
    payment(Gpay())

elif choice==3:
    payment(cash())


