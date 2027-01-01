def withdraw(account, amount):
    if account.balance < amount:
        account.balance -= amount
    return account.balance
