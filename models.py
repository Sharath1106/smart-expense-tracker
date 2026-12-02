from datetime import datetime
from exceptions import InvalidAmountError, InvalidCategoryError


class Expense:
    ALLOWED_CATEGORIES = [
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Healthcare",
        "Education",
        "Others"
    ]

    def __init__(self,amount,category,description="",date=None,expense_id=None):
        self.id=expense_id
        self.amount=amount
        self.category=category
        self.description=description
        self.date=date or datetime.now().strftime("%Y-%m-%d")

    @property
    def amount(self):
        return self.__amount

    @amount.setter
    def amount(self,value):
        if float(value)<=0:
            raise InvalidAmountError("Amount must be greater than zero")
        self.__amount= round(float(value),2)

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self,value):
        if value not in self.ALLOWED_CATEGORIES:
            raise InvalidCategoryError("Invalid Expense Category")
        self.__category= value

    def __repr__(self):
        return f"Expense({self.amount}, {self.category!r}, {self.date})"