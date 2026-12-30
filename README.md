# Personal Expense Analyzer

A command-line Python program that analyzes financial
transactions from a CSV file and generates a financial report.

## Features

- Calculate total income and expenses
- Calculate net savings and savings rate
- Break down spending by category
- Identify the largest individual expense
- Handle invalid transactions

## Requirements

- Python 3.10+
- No external dependencies

## Usage

Run the program from the project directory:

```bash
python3 main.py
```

## Input Format

Transactions must be stored in a CSV file with the following format:

```csv
date,description,category,amount
2026-12-01,Paycheck,Income,450.00
2026-12-02,Steam,Entertainment,-29.99
```

Positive amounts represent income, while negative amounts
represent expenses.

## Project Structure

```text
personal-expense-analyzer/
├── main.py
├── transactions.csv
└── README.md
```

## Author

Eamon Healy
