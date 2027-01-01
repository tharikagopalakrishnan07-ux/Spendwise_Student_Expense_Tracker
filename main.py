
from fastapi import FastAPI
from database import create_table, add_transaction, view_transactions
from models import Transaction

app = FastAPI(
    title="Student Expense Tracker",
    version="1.0"
)

create_table()

@app.get("/")
def home():
    return {"message": "Student Expense Tracker API is running"}

@app.post("/transactions")
def create_transaction(transaction: Transaction):
    result = add_transaction(
        transaction.title,
        transaction.amount,
        transaction.category,
        transaction.transaction_type
    )
    return {"message": result}

@app.get("/transactions")
def get_transactions():
    transactions = view_transactions()
    return {
        "total_transactions": len(transactions),
        "transactions": transactions
    }


from database import delete_transaction

@app.delete("/transactions/{transaction_id}")
def remove_transaction(transaction_id: int):
    result = delete_transaction(transaction_id)
    return {"message": result}


from database import update_transaction

@app.put("/transactions/{transaction_id}")
def edit_transaction(transaction_id: int, new_amount: float):
    if new_amount <= 0:
        return {"error": "Amount must be greater than zero"}

    result = update_transaction(transaction_id, new_amount)
    return {"message": result}
