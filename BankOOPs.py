class bank:
    def __init__(self, ac_no, balance):
        self.ac_no = ac_no
        self.balance = balance

    def deposite(self, amount):
        self.balance = balance +amount
        print("The new Balance is: ", self.balance)

    def getBalance(self):
        print("Balance is : ", self.balance)


ac_no = 1020
balance = 10000
amount = 2100

b1 = bank(ac_no, amount)
b1.deposite(amount)
b1.getBalance()
