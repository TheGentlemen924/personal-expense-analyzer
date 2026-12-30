from tkinter.constants import NONE

from data_parsing import Transaction

def calc_totals(transactions_list: list[Transaction]) -> tuple[int, float, float, float, float]:
    transaction_total = 0
    total_income = 0
    total_expenses = 0
    net_savings = 0
    for transaction in transactions_list:
        transaction_total += 1
        net_savings += transaction.amount
        if transaction.amount > 0:
            total_income += transaction.amount
        else:
            total_expenses += transaction.amount
    savings_rate = (net_savings / total_income) * 100
    return (
        transaction_total,
        total_income,
        total_expenses,
        net_savings,
        savings_rate,
    )

def cat_spending_calc(transactions_list: list[Transaction]) -> dict[str, float]:
    cat_totals: dict[str, float] = {
        "Transportation": 0,
        "Shopping": 0,
        "Entertainment": 0,
        "Food": 0,
    }
    for transaction in transactions_list:
        if transaction.category == "Transportation":
            cat_totals["Transportation"] += abs(transaction.amount)
        elif transaction.category == "Shopping":
            cat_totals["Shopping"] += abs(transaction.amount)
        elif transaction.category == "Entertainment":
            cat_totals["Entertainment"] += abs(transaction.amount)
        elif transaction.category == "Food":
            cat_totals["Food"] += abs(transaction.amount)
    return cat_totals

def get_largest_expense(transactions_list: list[Transaction]) -> Transaction | None:
    largest_transaction:Transaction | None = None
    for transaction in transactions_list:
        if (largest_transaction is None or transaction.amount < largest_transaction.amount) and transaction.amount < 0:
            largest_transaction = transaction
    return largest_transaction

def complete_calculations(transactions_list: list[Transaction]) -> tuple[
    int,
    float,
    float,
    float,
    float,
    dict[str, float],
    Transaction | None,
]:
    (
        transaction_total,
        total_income,
        total_expenses,
        net_savings,
        savings_rate,
    ) = calc_totals(transactions_list)
    cat_totals = cat_spending_calc(transactions_list)
    largest_transaction = get_largest_expense(transactions_list)
    return (
        transaction_total,
        total_income,
        total_expenses,
        net_savings,
        savings_rate,
        cat_totals,
        largest_transaction
    )
