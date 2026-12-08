print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance = self.balance + amount
            print('amount deposited')
        else:
            print('invalid amount')

    def withdraw(self, amount):
        if amount <= 0:
            print('invalid amount')
        elif amount > self.balance:
            print('insufficient balance')
        else:
            self.balance = self.balance - amount
            print('amount withdrawn')

    def __str__(self):
        return f'account holder : {self.name} | balance : Rs {self.balance}'

account = BankAccount(input('enter account holder name :'))
while True:
    print('\n1. Deposit  2. Withdraw  3. Check balance  4. Exit')
    choice = input('enter your choice :')
    if choice == '1':
        account.deposit(float(input('enter amount :')))
    elif choice == '2':
        account.withdraw(float(input('enter amount :')))
    elif choice == '3':
        print(account)
    elif choice == '4':
        break
    else:
        print('invalid choice')
