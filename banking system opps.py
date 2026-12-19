class BankAccount:
    def __init__(self):
       self.balance=0
       print("welcome to the ATM machine")
    def deposite(self):
        amount=float(input("enter the amount: "))
        self.balance+=amount
        print("amount added: ",amount)
    def withdraw(self):
        amount=float(input("enter  the amount: "))
        if self.balance>= amount:
            self.balance-=amount
            print("withdraw: ",amount)
        else:
            print("insufficient balance")
    def display(self):
        print("\n net available balance= ",self.balance)
account=BankAccount()
account.deposite()
account.display

account.withdraw()
account.display()        
