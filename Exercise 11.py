class Person:
  def __init__(self, name, money):
    self.name = name
    self.__money = money

  def get_money(self):
    return self.__money

  def set_money(self, amount):
    self.__money = amount

p1 = Person("Bill", 2000)
print(p1.name)
print(p1.get_money())
print(p1._Person__money)
p1.set_money(3000)
print(p1.get_money())

class Account:
  def __init__(self, balance):
    self._balance = balance

  @property
  def balance(self):
    return self._balance

  @balance.setter
  def balance(self, amount):
    self._balance = amount

acc = Account(1500)
print()
print(acc.balance) # Καλώ τον getter.
acc.balance = 2500 # Καλώ τον setter.
print(acc.balance)
