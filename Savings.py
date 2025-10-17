from Bank import Bank

class Savings(Bank):
    intrest_amount = 0
    def __init__(self, customer_name, current_balance, minimum_balance, intrest_rate):
        super().__init__(customer_name, current_balance, minimum_balance)
        self.intrest_rate = intrest_rate
    def apply_intrest(self):
        intrest = self.current_balance * (self.intrest_rate/100)
        self.current_balance += intrest
        print(f"Intrest of ${intrest:.2f} applied.")