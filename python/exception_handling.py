# #Airthmatic exception
# try:#takes risky code
#     print(10/0)#will give exception
# except ZeroDivisionError as e:
#     print(e)#prints default msg
# try:#takes risky code
#     print(10/0)#will give exception
# except ZeroDivisionError:# ZeroDivisionError isnt necessary to define
#     print("Cannot be divided by 0")#prints custom msg
#now let's make this shit common
# try:
#     ip=int(input("Enter your age"))#only takes integer
#     print(ip/0)
# except Exception as e: #Exception is parent of all class so it handles all types of errors
#     print(e)
# #nested except(multiple except blocks)
# try:
#     ip=int(input("Enter your age"))#only takes integer
#     print(ip/0)
# except ValueError: 
#     print("Enter only numbers")
# except ZeroDivisionError:
#     print("Cannot be divided by zero")
# try:
#     ip=int(input("Enter your age"))#only takes integer
#     # print(ip/0)
# except : 
#     print("age is integer not bunch of  letters")
# else :#only gets excecuted when there's no error
#     print("Thank God u got brains")
# finally:#will get excecuted no matter what
#     print("We are terminating bye bye!!!!")
# class pwdNotMatch(Exception):
#     pass# Acts as placeholder
# try:
#     if 1234==int(input("Enter password")):
#         print("Password has been matched")
#     else:
#         raise pwdNotMatch("Password is incorrect")#this is set as pre-defined class
# except pwdNotMatch as e:    
#     print(e)#prints "Password is incorrect"
#case study: take user input if amt is between 0 and 100 withdraw the amt
#if not inbetween the range then raise the custom exception
class notInRange(Exception):
    pass
amt=1000
try:
    ip=int(input("Enter the amount betwwen 0 to 100"))
    if ip>0 and ip<=1000:
        amt-=ip
        print(f"Current amt is {amt}")
    else:
        raise notInRange("Entered amount is not in range")
except notInRange as e:
    print(e)



    

    