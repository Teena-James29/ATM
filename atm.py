class ATM:
    def __init__(self, name, pin, balance=0):
        self.name = name
        self.pin = pin
        self.balance = balance

    def check_balance(self, entered_pin):
        if entered_pin == self.pin:
            print("Balance:", self.balance)
        else:
            print("Wrong PIN!")

    def deposit(self, amount, entered_pin):
        if entered_pin == self.pin:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Wrong PIN!")

    def withdraw(self, amount, entered_pin):
        if entered_pin == self.pin:
            if amount <= self.balance:
                self.balance -= amount
                print("Withdrawn:", amount)
            else:
                print("Insufficient balance!")
        else:
            print("Wrong PIN!")

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.pin:
            self.pin = new_pin
            print("PIN changed successfully.")
        else:
            print("Wrong old PIN!")


atm = ATM("Teena", 1234, 1000)
atm.check_balance(1234)
atm.deposit(500, 1234)
atm.withdraw(300, 1234)
atm.change_pin(1234, 4321)
atm.check_balance(4321)