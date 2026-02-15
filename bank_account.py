class BankAccount:
    bank_title = "Global Trust Bank"

    def __init__(self, customer_name, current_balance, minimum_balance,
                 account_number, routing_number):

        self.customer_name = customer_name
        self._account_number = account_number      # Protected member
        self.__routing_number = routing_number     # Private member
        self.current_balance = current_balance
        self.minimum_balance = minimum_balance

    def get_routing_number(self):
        return self.__routing_number

    def deposit(self, amount):
        if amount > 0:
            self.current_balance += amount
            print(f"Deposited ${amount}. New balance: ${self.current_balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return

        if self.current_balance - amount < self.minimum_balance:
            print("Withdrawal denied. Balance would fall below minimum balance.")
        else:
            self.current_balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.current_balance}")

    def print_customer_information(self):
        print("----- Account Information -----")
        print(f"Bank: {BankAccount.bank_title}")
        print(f"Customer Name: {self.customer_name}")
        print(f"Account Number: {self._account_number}")
        print(f"Current Balance: ${self.current_balance}")
        print(f"Minimum Balance: ${self.minimum_balance}")
        print("--------------------------------")
