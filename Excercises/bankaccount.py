# Class BankAccount with owner and balance (starts at 0)
# deposit(amount) adds money
# withdraw(amount) raises ValueError if balance is too low
# __str__ shows: Ali: Rs 5,000
# Bonus: keep a list of transactions

class BankAccount:
    def __init__(self, owner):
        self._owner = owner
        self._balance = 0
        self._transaction = []

    def validate_amount(self, amount):
        amount_value = None
        try:
            amount_value = int(amount)
        except ValueError:
            print('Invalid value')

        if amount_value < 0:
            raise ValueError('Value should be positive')

        return amount_value
        
    def deposit(self, amount):
        amt = self.validate_amount(amount)
        if amt != None:
            self._transaction.append(f'Deposited: {amt}')
            self._balance += amt

    def withdraw(self, amount):
        amt = self.validate_amount(amount)
        # if balance is 3000 and withdraw amount 5000

        if amt != None:
            newbalance = self._balance - amount
            if(newbalance < 0):
                raise ValueError('balance is too low')
            
            self._balance -= amount
            self._transaction.append(f'Withdraw: {amt}')

    def __str__(self):
        return f'{self._owner}: Rs {self._balance}'

    def transactions(self):
        return self._transaction

ali = BankAccount('Ali')
ali.deposit(5000)
print(ali)
ali.withdraw(3000)
print(ali)
# ali.withdraw(3000)
# print(ali)
print(ali.transactions())






    
        

