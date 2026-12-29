class BankAccount:
    def __init__(self, name , balance, account_number):
        self.name = name #public attribute
        self._balance = balance  # Protected attribute
        self.__account_number = account_number  # Private attribute

    def get_balance(self): #getter 
        return self._balance
 
    def set_balance(self, newBalance): #setter
        self._balance = newBalance


account1 = BankAccount("John Doe", 1000, "123456789")

print(account1.name)  # Accessible
print(account1._balance)  # Accessible but should be treated as protected
# print(account1.__account_number)  # Not accessible, will raise AttributeError