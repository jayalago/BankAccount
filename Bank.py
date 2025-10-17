import random

class Bank:
    # class attribute
    bank_name = "Bank_of_J"
    # constructor
    def __init__(self, customer_name, current_balance, minimum_balance):
        #instance variable
        self.customer_name = customer_name
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance
        bank_name = Bank.bank_name
        #added var
        self.account_number = self._account_number()
        self.route_number = self.__route_number()
    # methods
    def deposit(self, amount):
        self.current_balance += amount
        print(f"Deposit of: ${amount:.2f}")
    def withdraw(self, amount):
        #validation
        if self.current_balance > self.minimum_balance:
            self.current_balance -= amount
            print(f"Withdrawal of: ${amount:.2f}")
        else:
            print("Insufficient funds")
    def _account_number(self, length = 10):
        lower_bound = 10**(length-1) #Smallest num len
        upper_bound = (10**length)-1 #Largest num len
        return random.randint(lower_bound, upper_bound)
    def __route_number(self, length = 9):
        lower_bound = 10**(length-1)
        upper_bound = (10**length)-1
        return random.randint(lower_bound, upper_bound)
    def get_routing_number(self):
        return self.route_number
    def get_current_balance(self):
        return self.current_balance
    def print_customer_info(self):
        print("Bank: " + self.bank_name)
        print("Customer Name: " + self.customer_name)
        print(f"Account Number: {self.account_number}")
        print(f"Route Number: {self.get_routing_number()}")
        print(f"Current balance: {self.current_balance:.2f}")
        print(f"Minimum Balance: {self.minimum_balance:.2f}")