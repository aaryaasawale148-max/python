from abc import ABC, abstractmethod

class Bank(ABC):
    def __init__(self):
        self.__balance = 5000

    def show(self):
        pass

    def display(self):
        print("Balance:", self.__balance)

class Account(Bank):
    def show(self):
        print("Bank Account Details")

a = Account()
a.show()
a.display()
