# Smart Expense Tracker (CLI)

A modular command-line personal finance application built with Python and SQLite. Record daily expenses, validate inputs with OOP, track category-wise spending, and export reports to CSV—using only Python's standard library.

## Features
- **Add Expenses:** Record amount, category, description, and date (defaults to today).
- **Input Validation:** Enforces positive amounts and predefined categories via `@property` setters and custom exceptions.
- **View All Expenses:** Displays a formatted table sorted by most recent date.
- **Spending Summary:** Calculates total spending and a category-wise breakdown.
- **Delete Expenses:** Remove records by Expense ID.
- **CSV Export:** Export all saved expenses to a `.csv` file with UTF-8 encoding.

## Allowed Categories
`Food` | `Travel` | `Shopping` | `Bills` | `Healthcare` | `Education` | `Others`

## Project Structure
```text
smart-expense-tracker/
├── .gitignore      # Excludes venv, cache, local .db and .csv files
├── README.md       # Project documentation
├── exceptions.py   # Custom exception hierarchy
├── models.py       # Expense class with @property encapsulation & datetime
├── database.py     # SQLite CRUD operations & context manager
├── exporter.py     # CSV export utility
└── main.py         # Interactive CLI menu
```

## Python Concepts Practiced
- **OOP & Encapsulation:** `@property` getters and setters for data validation
- **Custom Exceptions:** `ExpenseTrackerError`, `InvalidAmountError`, `InvalidCategoryError`, `ExpenseNotFoundError`
- **Context Managers:** `__enter__` and `__exit__` for safe SQLite transactions (auto-commit, rollback on error, auto-close)
- **SQLite (`sqlite3`):** Table creation, parameterized queries, aggregations (`SUM`, `GROUP BY`)
- **Standard Library:** `csv` and `datetime` (zero external dependencies)

## Prerequisites
- Python 3.10+

## How to Run
1. **Clone the repository:**
   ```cmd
   git clone [https://github.com/YOUR_USERNAME/smart-expense-tracker.git](https://github.com/YOUR_USERNAME/smart-expense-tracker.git)
   cd smart-expense-tracker
   ```

2. **Run the application:**
   ```cmd
   python main.py
   ```

*(No `pip install` needed—the project uses only Python's built-in libraries.)*

## Sample Output
```text
=== Smart Expense Tracker ===
1. Add Expense
2. View All Expenses
3. View Total & Category Breakdown
4. Delete Expense
5. Export to CSV
6. Exit
Choose an option (1-6): 2

ID  | Date       | Category      | Amount     | Description
-----------------------------------------------------------------
1   | 2026-12-02 | Food          | ₹   250.00 | Lunch
2   | 2026-12-02 | Travel        | ₹    45.50 | Auto
```