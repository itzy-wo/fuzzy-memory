class banking:
    def __init__(self,acno,name,amt,pin):
        self.__acno=acno
        self.name=name
        self.amt=amt
        self.__pin=pin
    #method for deposit
    def deposit(self):
        print("You have been directed to deposit portal")
        acno=int(input("Enter your account number"))
        pin=int(input("Enter your pin"))
        if self.__acno==acno and self.__pin==pin:
            while True:
                depamt=float(input("Enter the amt u wanna deposit"))
                print(depamt)
                if depamt<=0.00:
                    print("You cannot deposit 0.Please enter amount greater than 0 ")
                else:
                    self.amt+=depamt
                    print(f"Amount is deposited \nCurrent amount {self.amt}")
                    break
        else:
            print("INvalid credentials")
        else:
            print("")
    def withdraw(self):
        print("You have been directed to withdraw portal")
        acno=int(input("Enter your account number"))
        pin=int(input("Enter your pin"))
        if self.__acno==acno and self.__pin==pin:
            
            wamt=float(input("Enter the amt u wanna withdraw"))
            # print(depamt)
            if wamt<self.amt and self.amt-wamt>=200:
                self.amt-=wamt
                print(f"Amount is withdraw \nCurrent amount {self.amt}")
            else:
                print("Not applicable amount is insufficient")
        else:
            print("Incorrect account number and print")
    def login(self):
        print("You are directed to login portal")
        acno=int(input("Enter your account number"))
        pin=int(input("Enter your pin"))
        if self.__acno==acno and self.__pin==pin:
            return 1
        else:
            print("INvalid credentials")
                        
name=input("Enter your name")
acno=int(input("Enter your account number"))
pin=int(input("Enter your pin"))

amt=float(input("ENter the amount u have"))
if amt >=500.00:
    b=banking(acno,name,amt,pin)
    print("Your account has been created")
    if b.login():
        print(f"Login sucessful\n")
        while True:
            ch=int(input("Menu:\n1.Deposit \n2.Withdraw\n3. exit"))
            
            if ch==1:
                b.deposit()
            elif ch==2:
                b.withdraw()
            elif ch==3:
                break
else:
    print("Insufficient Amount we are terminating program")

