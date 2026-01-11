import getpass
import os

# ----------------- BANK CLASS -----------------
class BankAccount:
    def __init__(self, name):
        self.name = name
        self.balance = 0
        self.load_data()

    def load_data(self):
        if os.path.exists("accounts.txt"):
            with open("accounts.txt", "r", encoding="utf-8") as f:
                for line in f:
                    user, bal = line.strip().split(",")
                    if user == self.name:
                        self.balance = float(bal)

    def save_data(self):
        data = {}

        if os.path.exists("accounts.txt"):
            with open("accounts.txt", "r", encoding="utf-8") as f:
                for line in f:
                    user, bal = line.strip().split(",")
                    data[user] = bal

        data[self.name] = self.balance

        with open("accounts.txt", "w", encoding="utf-8") as f:
            for user, bal in data.items():
                f.write(f"{user},{bal}\n")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.save_data()
            print("✅ Deposit successful!")
        else:
            print("❌ Invalid amount")

    def withdraw(self, amount):
        if amount > self.balance:
            print("❌ Insufficient balance!")
        else:
            self.balance -= amount
            self.save_data()
            print("✅ Withdrawal successful!")

    def check_balance(self):
        print("Balance: ****")
        show = input("Show balance? (y/n): ")
        if show.lower() == "y":
            print(f"💰 Balance: Rs.{self.balance}")

# ----------------- LOGIN SYSTEM -----------------
users = {
    "username": "password",
    "admin": "admin"
}

print("====== BANK LOGIN ======")

attempts = 3
while attempts > 0:
    username = input("Username: ")
    password = getpass.getpass("Password: ")

    if username in users and users[username] == password:
        print("✅ Login successful!\n")
        break
    else:
        attempts -= 1
        print(f"❌ Wrong login! Attempts left: {attempts}")

if attempts == 0:
    print("🔒 Account locked. Try again later.")
    exit()

# ----------------- MAIN PROGRAM -----------------
account = BankAccount(username)

while True:
    print("\n====== BANK MENU ======")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        amt = float(input("Enter amount: "))
        account.deposit(amt)

    elif choice == "2":
        amt = float(input("Enter amount: "))
        account.withdraw(amt)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        print("\n✅ Thank you for using the Bank System.")
        print("🔒 Session ended safely.")
        break

    else:
        print("❌ Invalid choice!")
