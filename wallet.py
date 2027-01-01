def withdraw(account, amount):
    if account.balance >= amount:
        account.balance -= amount
    return account.balance


def deposit(account, amount):
    account.balance += amount
    return account.balance


def transfer(sender, receiver, amount):
    if sender.balance >= amount:
        sender.balance -= amount
        receiver.balance -= amount
