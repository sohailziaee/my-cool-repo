from savings_account import SavingsAccount
from checking_account import CheckingAccount

# Create Savings Accounts
savings1 = SavingsAccount("Alice Johnson", 1000, 200,
                          "SAV1001", "RT001", 0.05)

savings2 = SavingsAccount("Bob Smith", 2000, 300,
                          "SAV1002", "RT002", 0.03)

# Create Checking Accounts
checking1 = CheckingAccount("Carol White", 1500, 100,
                            "CHK2001", "RT003", 500)

checking2 = CheckingAccount("David Brown", 800, 100,
                            "CHK2002", "RT004", 300)

print("=== Scenario: Checking Account Withdrawal ===")
checking1.print_customer_information()
checking1.withdraw(200)
checking1.transfer(600)  # Exceeds transfer limit
checking1.transfer(400)  # Valid transfer

print("\n=== Savings Account Interest ===")
savings1.print_customer_information()
savings1.apply_interest()

print("\n=== Testing Second Instances ===")
savings2.apply_interest()
checking2.transfer(200)


