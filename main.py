from Savings import Savings
from Checkings import Checkings

class main:

    print("~~~~~~ Simulation Started ~~~~~~")
    #Savings account opened
    customer_one = Savings("Jane West", 50090, 100, 3.2)
    customer_one.print_customer_info()
    print("~~~~~~")
    #Seeing if intrest works and a deposit
    print("Applying intrest...")
    customer_one.apply_intrest()
    print("Applying deposit...")
    customer_one.deposit(300)
    #Updated balance
    print(f"Updated balance: ${customer_one.get_current_balance():.2f}")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    #Checkings account opened
    customer_two = Checkings("John Smith", 39045, 100, 500)
    customer_two.print_customer_info()
    #Seeing if transfer works and a withdrawal
    print("~~~~~~")
    print("Applying transfers...")
    customer_two.transfer(400)
    print("Applying withdraw...")
    customer_two.withdraw(120)
    print(f"Updated balance: ${customer_two.get_current_balance():.2f}")
