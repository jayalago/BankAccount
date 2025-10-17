from Bank import Bank

class Checkings(Bank):
    def __init__(self, customer_name, current_balance, minimum_balance, transfer_limiter):
        super().__init__(customer_name, current_balance, minimum_balance)
        self.transfer_limit = transfer_limiter

    def transfer(self, amount):
        if amount > self.transfer_limit:
            print("Exceed transfer limit")
        elif amount > self.current_balance:
            print("Insufficient funds")
        else:
            self.current_balance -= amount
            print(f"Transfer of ${amount:.2f} applied.")