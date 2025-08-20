import csv
from datetime import datetime

class Transaction:
    def _init(self, date, type, category, amount, description):
        self.date = date
        self.type = type_  
        self.category = category
        self.amount = float(amount)
        self.description = description

class ExpenseTracker:
    def _init_(self, filename='transactions.csv'):
        self.filename = filename
        try:
            with open(self.filename, 'x', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Date', 'Type', 'Category', 'Amount', 'Description'])
        except FileExistsError:
            pass
    def add_transaction(self, transaction):
        with open(self.filename, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([transaction.date, transaction.type, transaction.category,
                             transaction.amount, transaction.description])
        print("Transaction added successfully!")
    def view_transactions(self):
        with open(self.filename, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                print(row)

    def summary(self):
        income, expense = 0, 0
        with open(self.filename, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['Type'] == 'Income':
                    income += float(row['Amount'])
                else:
                    expense += float(row['Amount'])
        balance = income - expense
        print(f"Total Income: {income}")
        print(f"Total Expense: {expense}")
        print(f"Balance: {balance}")
tracker = ExpenseTracker()
while True:
    print("\n1. Add Transaction\n2. View Transactions\n3. Summary\n4. Exit")
    choice = input("Choose an option: ")

    if choice == '1':
        date = datetime.now().strftime("%Y-%m-%d")
        type_ = input("Type (Income/Expense): ")
        category = input("Category: ")
        amount = input("Amount: ")
        description = input("Description: ")
        t = Transaction(date, type_, category, amount, description)
        tracker.add_transaction(t)

    elif choice == '2':
        tracker.view_transactions()

    elif choice == '3':
        tracker.summary()

    elif choice == '4':
        break
    else:
        print("Invalid choice! Try again.")