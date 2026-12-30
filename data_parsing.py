import csv



class Transaction:
    def __init__(self, date: str, description: str, category: str, amount: float) -> None:
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

transactions: list[Transaction] = []

with open("transactions.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        transactions.append(Transaction(row["date"], row["description"], row["category"], float(row["amount"])))



for transaction in transactions:
    print(
        transaction.date,
        transaction.description,
        transaction.category,
        transaction.amount,
    )
