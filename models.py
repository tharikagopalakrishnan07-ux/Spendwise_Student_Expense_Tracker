
from pydantic import BaseModel, field_validator

class Transaction(BaseModel):
    title: str
    amount: float
    category: str
    transaction_type: str

    @field_validator("amount")
    @classmethod
    def check_amount(cls, value):
        if value <= 0:
            raise ValueError("Amount must be greater than zero")
        return value

    @field_validator("transaction_type")
    @classmethod
    def check_type(cls, value):
        if value not in ["Income", "Expense"]:
            raise ValueError("Type must be Income or Expense")
        return value
