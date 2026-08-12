from dataclasses import dataclass
from datetime import datetime
import mysql.connector


# The database in this project looks like that:
# id
# amount
# type - income or expense
# category - groceries, bills etc.
# description
# date

@dataclass
class Transaction:
    id: int | None
    amount: float
    category: str
    description: str
    date: str | None = None
    type: str = ""

    def __post_init__(self):  # Default values if left empty and setting type of transaction
        if self.date is None:
            self.date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.category = self.category.lower().capitalize()
        if self.amount >= 0:
            self.type = "Income"
        else:
            self.type = "Expense"
        self.category.lower().capitalize()


class dataBase:
    def __init__(self, host="localhost", user="root", password="", database="transactions"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.createTable()

    def connect(self):
        return (mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        ))

    def createTable(self):
        # Create table if it doesn't exist yet
        query = """CREATE TABLE IF NOT EXISTS transactions
        (
            id
            INTEGER
            PRIMARY
            KEY
            AUTO_INCREMENT,
            amount
            FLOAT
            NOT
            NULL,
            type
            VARCHAR
                   (
            20
                   ) NOT NULL,
            category VARCHAR
                   (
                       50
                   ) NOT NULL,
            description TEXT,
            date DATETIME NOT NULL) \
                """
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query)
        conn.commit()
        cursor.close()
        conn.close()

    def newTransaction(self, t: Transaction) -> Transaction:
        query = """
                INSERT INTO transactions(amount, type, category, description, date)
                VALUES (%s, %s, %s, %s, %s)"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, (t.amount, t.type, t.category, t.description, t.date))
        conn.commit()

        t.id = cursor.lastrowid
        cursor.close()
        conn.close()
        return t

    def GetAllTransactions(self) -> list:
        query = """SELECT * FROM transactions"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query)
        transactions = cursor.fetchall()
        cursor.close()
        conn.close()
        return transactions
    def getBalance(self) -> float:
        query = """SELECT SUM(amount) FROM transactions"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query)
        balance = cursor.fetchone()
        cursor.close()
        conn.close()
        if balance and balance[0] is not None:
            # noinspection PyTypeChecker
            return float(balance[0])
        return 0.0

    def removeTransaction(self, id: int):
        query = """DELETE FROM transactions WHERE id = %s"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, (id,))
        conn.commit()
        cursor.close()
        conn.close()





