class ExpenseTrackerError(Exception):
    """Base exception for all smart expense tracker errors"""
    pass

class InvalidAmountError(ExpenseTrackerError):
    """Raised when an expense amount is negative, zero or not a number."""
    pass

class InvalidCategoryError(ExpenseTrackerError):
    """ Raised when an expense category is not in the allowed list."""
    pass

class ExpenseNotFoundError(ExpenseTrackerError):
    """Raised when an expense ID does not exist in the database."""
    pass