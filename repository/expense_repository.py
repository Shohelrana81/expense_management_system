from db import session_local
from model.expense_model import PersonalExpense
from sqlalchemy import func

class ExpenseRepository:
    def __init__(self):
        self.connection = session_local()

    def add_expense(self, expense: PersonalExpense):
        self.connection.add(expense)
        self.connection.commit()
        self.connection.refresh(expense)
        return expense

    def update_expense(self, expense: PersonalExpense):
        self.connection.merge(expense)
        self.connection.commit()

    def get_expense_by_id(self, id: int):
        return self.connection.query(PersonalExpense).filter(PersonalExpense.id== id).first()


    def delete_expense(self, id: int):
        self.connection.query(PersonalExpense).filter(PersonalExpense.id == id).delete()
        self.connection.commit()

    def get_largest_expense(self):
        expense = self.connection.query(PersonalExpense).order_by(PersonalExpense.expense.desc()).all()
        return expense

    def get_all_expense(self):
        return self.connection.query(PersonalExpense).all()

    def get_total_expense(self):
        total = self.connection.query(func.sum(PersonalExpense.expense)).scalar()
        return total or 0.0