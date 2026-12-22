# class private:
#     def __init__(self,name,age,password):
#         self.name=name
#         self._age=age
#         self.__password=password
#     #getter for private variable
#     def getPwd(self):
#         print(self.__password)
#     #setter for private variable
#     def setPwd(self):
#         pwd=input("Enter password")
#         print(f"old password {self.__password}")
#         self.__password=pwd
#         print(f"password updated {self.__password}")
#     #private method
#     def __pvt(self):
#         print("I am private")
#     def accPvt(self):
#         return self.__pvt()
# p=private("ram",20,"ram@123")
# print(p.name,p._age)
# # p.getPwd()
# # p.setPwd()
# p.accPvt()
#login system
import random
import time
class loginSystem:
    def __init__(self,name,password):
        self.name=name
        self.__password=password
        print("Registration is sucessful")
    #creation of login system
    def login(self):
        count=0
        
        while count<3:
            name=input("enter name")
            pwd=int(input("enter password"))
            if self.name==name and self.__password==pwd:
                print("Login is sucessful")
                return
            else:
                print("Invalid credentials")
                count+=1
                print(f"Attempt ={count}")
        check=input("Do u wanna generate otp for changing your password \n [y/n]")
        if check.lower()=='y':
            print("You will be directed to otp generation method")
            self.generateOtp()
        elif check.lower()=='n':
                print("OKKKK")
    def generateOtp(self):
        otp=random.randint(999,9999)
        print(f"Your otp is {otp}")
        import threading #let's more than 1 task to run
        #Timer() is a in built function in threading
        global expired
        expired=False
        def done():
            # import sys
            print("\nTime's up")
            global expired
            expired=True

        time=threading.Timer(10,done)
        time.start()#starts the timer
        #putting loop into infinity loop
        print("Lol")
        while True:
            print(expired)
            if expired == True:
                return
        
            else:
                print("I am in loop")
                check=int(input("Enter otp"))
                if check == otp:
                    print(f"Otp was correct login sucesssful")
                    time.cancel()
                    break
                else:
                    print(f"Wrong otp try again")
        # print("YOu are directed to main page")
    def updatePwd(self):
        oldpwd=int(input("Enter old password"))
        if oldpwd == self.__password:
            print(f"Previous password {self.__password}")
            self.__password=int(input("Enter new password"))
            print(f"Updated password {self.__password}")
        else:
            print(f"Old password was incorrect")
ls=loginSystem("ram",1234)
# ls.login(input("enter name"),int(input("enter password")))
# print(random.randint(999,9999))

ls.generateOtp()
# ls.login()
# ls.updatePwd()

