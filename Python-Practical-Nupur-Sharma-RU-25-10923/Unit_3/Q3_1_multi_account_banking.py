# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_no, owner, balance=0):
        if not self.validate_account_number(account_no):
            raise ValueError("Account number must contain 6-12 digits.")
        self._account_no = account_no
        self.owner = owner
        self.__balance = float(balance)
        self.history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        if other is self:
            print("Cannot transfer to the same account.")
            return
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Transferred {amount:.2f} to {other._account_no}")
        other.history.append(f"Received {amount:.2f} from {self._account_no}")

    def show(self):
        print(f"{self.owner} | Account: {self._account_no} | Balance: {self.__balance:.2f}")

accounts = {}
while True:
    print("\n1 Create account 2 Deposit 3 Withdraw 4 Transfer")
    print("5 Show accounts 6 Update interest rate 7 Show history 0 Exit")
    choice = input("Choose: ")
    try:
        if choice == "1":
            number = input("6-12 digit account number: ")
            if number in accounts:
                print("Account already exists.")
                continue
            owner = input("Account holder name: ")
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, owner, balance)
            print("Account created.")
        elif choice in {"2", "3", "4", "7"}:
            number = input("Account number: ")
            if number not in accounts:
                print("Account not found.")
                continue
            account = accounts[number]
            if choice == "2":
                account.deposit(float(input("Amount: ")))
            elif choice == "3":
                account.withdraw(float(input("Amount: ")))
            elif choice == "4":
                target = input("Receiver account number: ")
                if target not in accounts:
                    print("Receiver not found.")
                else:
                    account.transfer(accounts[target], float(input("Amount: ")))
            else:
                print("\n".join(account.history))
        elif choice == "5":
            for account in accounts.values():
                account.show()
            print("Total accounts:", BankAccount.total_accounts)
            print("Interest rate:", BankAccount.interest_rate, "%")
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New annual interest rate (%): ")))
            print("Interest rate updated.")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)
