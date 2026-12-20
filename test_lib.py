test = {
    "income": 105000,
    "expenses": 27450,
    "balance": 77550,
    "transaction_count": 12,
    "by_category": {"Еда": 2000}
}
income = [t[1] for t in test.items()]
print(income)