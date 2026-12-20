# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0  # percent

    def __init__(self, account_number, holder, balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 digits")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = float(balance)            # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {balance:.2f}")

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def validate_account_number(num):
        return num.isdigit() and 8 <= len(num) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:   # overdraft protection
            raise ValueError("Insufficient funds - overdraft not allowed")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.history.append(f"Received {amount:.2f} from {self._account_number}")

    def __str__(self):
        return f"{self._account_number} | {self.holder} | Balance: {self.__balance:.2f}"


def pick(accounts, prompt):
    num = input(prompt)
    if num not in accounts:
        raise KeyError("Account not found")
    return accounts[num]


def main():
    accounts = {}
    menu = ("1.Create  2.Deposit  3.Withdraw  4.Transfer  5.Show  "
            "6.History  7.Set rate  8.Exit")
    while True:
        print("\n" + menu)
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                n = input("Account number (8-12 digits): ")
                accounts[n] = BankAccount(n, input("Holder: "), float(input("Opening balance: ")))
                print("Created. Total accounts:", BankAccount.total_accounts)
            elif ch == "2":
                pick(accounts, "Account: ").deposit(float(input("Amount: ")))
            elif ch == "3":
                pick(accounts, "Account: ").withdraw(float(input("Amount: ")))
            elif ch == "4":
                src = pick(accounts, "From account: ")
                dst = pick(accounts, "To account: ")
                src.transfer(dst, float(input("Amount: ")))
            elif ch == "5":
                for a in accounts.values():
                    print(a)
                print(f"Total accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
            elif ch == "6":
                for line in pick(accounts, "Account: ").history:
                    print(" -", line)
            elif ch == "7":
                BankAccount.update_interest_rate(float(input("New rate %: ")))
            elif ch == "8":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
