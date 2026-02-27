class TahFirstbank:
    def __init__(self, name, password, address, balance):
        self.name = name 
        self.password = password 
        self.address = address 
        self.balance = balance 
    
    def deposit(self, amount):
        self.balance += amount
        print('thanks ' + self.name + ' for depositing $' + str(amount) + '. New balance: $' + str(self.balance))

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print('thanks ' + self.name + ' for withdrawing $' + str(amount) + '. New balance: $' + str(self.balance))
        else:
            print('Insufficient funds')

    def accessAccount(self):
        print('Welcome to TahFirstbank, ' + self.name)

    def transfer(self, other_account, amount):
        if self.balance >= amount:
            self.balance -= amount
            other_account.balance += amount
            print('Transfer successful. New balance: $' + str(self.balance))
        else:
            print('Insufficient funds for transfer')
account_1 = TahFirstbank("John" , "123$" , "123 Main St" , 1000)

























