# Unit 3 - Question 3.1
# Banking Application using OOP

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self._account_number = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate(acc_no):
        return acc_no.isdigit() and len(acc_no) >= 4

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred " + str(amount))
            other.history.append("Received " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show_balance(self):
        print("Account:", self._account_number)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate


accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Show Balance")
    print("6. Update Interest Rate")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter account number: ")

        if BankAccount.validate(acc) and acc not in accounts:
            balance = float(input("Enter opening balance: "))
            if balance >= 0:
                accounts[acc] = BankAccount(acc, balance)
                print("Account created")
            else:
                print("Invalid balance")
        else:
            print("Invalid or existing account number")

    elif choice == "2":
        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account not found")

    elif choice == "3":
        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account not found")

    elif choice == "4":
        acc1 = input("Sender account: ")
        acc2 = input("Receiver account: ")

        if acc1 in accounts and acc2 in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc1].transfer(accounts[acc2], amount)
        else:
            print("Account not found")

    elif choice == "5":
        acc = input("Enter account number: ")
        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account not found")

    elif choice == "6":
        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
            print("Interest rate:", BankAccount.interest_rate)
        else:
            print("Invalid rate")

    elif choice == "7":
        break

    else:
        print("Invalid choice")

print("Total Accounts:", BankAccount.total_accounts)
