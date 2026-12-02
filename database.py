import sqlite3
from models import Expense

class ExpenseDatabase:
    def __init__(self,db_name="Expense.db"):
        self.db_name=db_name
        self.conn=None
        self.cursor=None

    def __enter__(self):
        self.conn=sqlite3.connect(self.db_name)
        self.cursor=self.conn.cursor()
        self._create_table()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.conn.commit()

        else:
            self.conn.rollback()

        self.conn.close()

    def _create_table(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   amount REAL NOT NULL, category TEXT NOT NULL,
                   description TEXT, date TEXT NOT NULL)""")
        

    def add_expense(self, expense: Expense):
        self.cursor.execute(""" INSERT INTO expenses(amount,category,description,date) values(?,?,?,?)""",(expense.amount, expense.category, expense.description, expense.date),)
        return self.cursor.lastrowid

    def get_all_expenses(self):
        self.cursor.execute(
        "SELECT id, amount, category, description, date FROM expenses ORDER BY date DESC" )
        return self.cursor.fetchall()
    def get_category_totals(self):
        self.cursor.execute("""
        SELECT category, ROUND(SUM(amount), 2) as total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
        """
        )
        return self.cursor.fetchall()

    def get_total_spending(self):
        self.cursor.execute("SELECT ROUND(COALESCE(SUM(amount), 0), 2) FROM expenses")
        return self.cursor.fetchone()[0]

    def delete_expense(self, expense_id):
        self.cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        return self.cursor.rowcount > 0
            
    
    
