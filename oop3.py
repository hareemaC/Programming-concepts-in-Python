class BankAccount:
    def __init__(self):
        self.__name = ""
        self.__balance = 0.0
    
    def set_name(self,name):
        self.__name = name
    
    def set_balance(self,balance):
        self.__balance = balance
    
    def deposit(self,amount):
        self.__balance = self.__balance + amount
    
    def withdraw(self,amount):
        if amount > self.__balance:
            print("insufficient funds")
        else:
            self.__balance = self.__balance - amount

    def checkbalance(self):
        print(self.__balance)

ali_ahmed = BankAccount()
ali_ahmed.set_name("Ali Ahmed")
ali_ahmed.set_balance(5000)
ali_ahmed.deposit(1500)
ali_ahmed.checkbalance()
ali_ahmed.withdraw(2000)
ali_ahmed.checkbalance()
ali_ahmed.withdraw(6000)
ali_ahmed.checkbalance()
