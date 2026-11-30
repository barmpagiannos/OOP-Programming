class Wallet:
  def __init__(self, owner, balance = 0.0):
    self.owner = owner
    self.transactions = []
    if balance < 0:
      print("\nΣφάλμα, το ποσό δεν γίνεται να είναι αρνητικό.")
      self.balance = 0.0
    else:
      self.balance = balance
      self.transactions.append(f"Αρχική κατάθεση: +{self.balance}$")

  def deposit(self, amount):
    if amount <= 0:
      print("\nΤο ποσό κατάθεσης δεν γίνεται να είναι αρνητικό.")
    else:
      self.balance += amount
      self.transactions.append(f"Κατάθεση: +{amount}$")

  def withdraw(self, amount):
    if amount > 0 and amount <= self.balance:
      self.balance -= amount
      self.transactions.append(f"Ανάληψη: -{amount}$")
    elif amount < 0:
      print("\nΤο ποσό ανάληψης δεν γίνεται να είναι αρνητικό.")
    elif amount > self.balance:
      print(f"\nΤο υπόλοιπο δεν επαρκεί για ανάληψη {amount}$")

  def show_history(self):
    print(f"\nΚάτοχος: {self.owner}.")
    print(f"Τρέχων υπόλοιπο: {self.balance}$")
    for i, transaction in enumerate(self.transactions, start=1):
      print(f"{i}. {transaction}")

  def transfer_amount(self, amount, target_wallet):
    if self.withdraw(amount): # Αν γυρίσει True.
        target_wallet.deposit(amount)


wallet1 = Wallet("Βασίλης", -10)
wallet2 = Wallet("Αντώνης", 150)

wallet1.show_history()
wallet1.deposit(50)
wallet1.deposit(60)

wallet1.show_history()
wallet1.withdraw(60)

wallet1.show_history()

wallet2.withdraw(50)
wallet2.show_history()

wallet1.transfer_amount(40, wallet2)
wallet1.show_history()
wallet2.show_history()

wallet2.transfer_amount(60, wallet1)
wallet1.show_history()
wallet2.show_history()