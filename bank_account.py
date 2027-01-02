class BankAccount:
    def __init__(self, owner, balance=0.00):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient funds!")
            
    def check_balance(self):
        print(f"""Dear {self.owner},
your available balance is ZMW {self.balance:.2f}
""")
        

olise = BankAccount("Olise") #i don't have to explain this, but initial balance was set to 0.00 in the parameter
                             # so it is fine it i don't put a balance argument 
olise.deposit(500.00)
olise.deposit(250.00)
olise.withdraw(800.00)
olise.check_balance()
