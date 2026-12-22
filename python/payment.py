from phonepay import phonepay
from gpay import gpay
from cash import cash
def payment(obj):
    obj.pay()
ch=int(input("Enter your choice \n1.Phone pay \n2.google pay\n3.cash"))
if ch==1:
    payment(phonepay())
if ch==2:
    payment(gpay())
if ch==3:
    payment(cash())
