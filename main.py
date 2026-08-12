from dbMgmt import *


def menu():
    print("\n1 - New transaction")
    print("2 - Show all transactions")
    print("3 - Calculate balance")
    print("4 - Delete transaction")
    print("0 - Quit")


def main():

    db = dataBase(
        host="localhost",
        user="root",
        password="",
        database="python",
    )
    while True:
        menu()
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("New transaction")
            try:
                amount = float(input("Enter amount: "))
                category = str(input("Enter category: "))
                desc = str(input("Enter description: "))

                t = Transaction(id=None, amount=amount, category=category, description=desc)
                db.newTransaction(t)
                print("Transaction has been added")

            except ValueError:
                print("Invalid input!")
        elif choice == 2:
            transactionsList = db.GetAllTransactions()
            if not transactionsList:
                print("No transactions found!")
            else:
                print("Show all transactions\n")
                print("ID | Amount | Type | Category | Description | Date")
                for t in transactionsList:
                    print(f"{t[0]} | {t[1]} | {t[2]} | {t[3]} | {t[4]} | {t[5]}")
        elif choice == 3:
            print("Calculate balance")
            print("Your current balance is: " + str(db.getBalance()))
        elif choice == 4:
            print("Delete transaction")
            try:
                id = int(input("Which one you would like to delete? ID: "))
                db.removeTransaction(id)
            except TypeError:
                print("Invalid input!")
        elif choice == 0:
            print("Bye!")
            break


if __name__ == "__main__":
    main()