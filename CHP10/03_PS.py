class Account:
  def __init__(self, balance):
    self.balance = balance

  def debit(self, ammount):
    self.balance -= ammount

  def credit(self, ammount):
    self.balance += ammount

aryan_acc = Account(10000)
aryan_acc.debit(1000)
print(aryan_acc.balance)
aryan_acc.credit(500)
print(aryan_acc.balance)