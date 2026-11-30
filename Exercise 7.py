class Product:
  def __init__(self, name, price, stock):
    self.name = name
    self.price = price # Η αρχική τιμή του προϊόντος.
    self.stock = stock # Το διαθέσιμο απόθεμα σε τεμάχια.

  def __str__(self):
    return f"{self.name} - {self.price}$ ({self.stock} τεμάχια απομένουν).\n"

class Customer:
  def __init__(self, name, money):
    self.name = name
    self.money = money # Το χρηματικό υπόλοιπο του πελάτη.
    self.products = [] # Λίστα με τα προϊόντα που έχει αγοράσει.

  def buy(self, product, discount = 0): # Έκπτωση ίσον με 0 αν δεν δοθεί ρητά.
    cost = product.price * ((100 - discount)/100) # Το κόστος του προϊόντος μετά την έκπτωση (αν υπάρχει).
    if product.stock >= 1 and self.money >= cost: # Αν υπάρχει τουλάχιστον ένα τεμάχιο απόθεμα ΚΑΙ
                                                  # τα χρήματα επαρκούν για το κόστος.
      self.money -= cost # Αφαιρείται το κόστος.
      product.stock -= 1 # Αφαίρεση ενός τεμαχίου από το απόθεμα.
      self.products.append(product) # Το προϊόν μπαίνει στη λίστα του πελάτη.
      return f"{self.name} επιτυχής αγορά {product.name}.\n"
    elif product.stock < 1:
      return f"Το προϊόν {product.name} δεν είναι διαθέσιμο.\n"
    elif self.money < cost:
      return f"Το υπόλοιπο ({self.money}$) δεν επαρκεί για την αγορά του προϊόντος {product.name} ({cost}$).\n"

  def __str__(self):
    return f"{self.name} - Υπόλοιπο: {self.money}$ - Έχει αγοράσει {len(self.products)} προϊόντα.\n"

class VIP(Customer):
  def __init__(self, name, money, discount):
    super().__init__(name, money)
    self.discount = discount # Ποσοστό έκπτωσης VIP πελάτη.

  def buy(self, product):
    return super().buy(product) # Καλεί τη μαμά με τις παραμέτρους του VIP.

  def __str__(self):
    line = super().__str__().strip() # Το .strip() αφαιρεί το \n από το τέλος
    return f"{line} - VIP (έκπτωση {self.discount}%).\n"

class Shop:
  def __init__(self, name):
    self.name = name
    self.products = [] # Λίστα με τα προϊόντα που πουλάει το κατάστημα.
    self.earnings = 0 # Ταμείο εσόδων.

  def register_product(self, product):
    for existing in self.products:
      if existing.name == product.name:
        return f"Υπάρχει ήδη προϊόν με το όνομα {product.name}.\n"
    self.products.append(product)
    return f"Καταχωρήθηκε το προϊόν {product.name} στη λίστα του καταστήματος.\n"

  def sell_product(self, product, customer):
    if product in self.products:
      old_money = customer.money
      message = customer.buy(product)
      self.earnings += old_money - customer.money
      return message
    else:
      return f"Το προϊόν {product.name} δεν βρίσκεται στον κατάλογο του καταστήματος.\n"

  def __str__(self):
    return f"{self.name} - Συνολικά Έσοδα: {self.earnings}$ - {len(self.products)} προϊόντα.\n"

####
# 1. Δημιουργία καταστήματος, προϊόντων και πελατών
shop = Shop("TechStore")

product1 = Product("Laptop", 1000.0, 1)
product2 = Product("Ακουστικά", 100.0, 3)
product3 = Product("Πληκτρολόγιο", 80.0, 2)

client = Customer("Νίκος", 900.0)
vip = VIP("Σοφία", 900.0, 20)

# 2. Καταχώρηση προϊόντων στον κατάλογο και έλεγχος διπλοεγγραφής
print(shop.register_product(product1))
print(shop.register_product(product2))
print(shop.register_product(product1))  # Αποτυγχάνει (υπάρχει ήδη)

# 3. Ο Νίκος προσπαθεί να αγοράσει μη καταχωρημένο προϊόν
print(shop.sell_product(product3, client))  # Αποτυγχάνει (εκτός καταλόγου)

# 4. Ο Νίκος προσπαθεί να αγοράσει το Laptop (δεν φτάνει το υπόλοιπό του)
print(shop.sell_product(product1, client))  # Αποτυγχάνει (1000.0 > 900.0)

# 5. Η Σοφία αγοράζει το Laptop με 20% έκπτωση (800.0€)
print(shop.sell_product(product1, vip))

# 6. Ο Νίκος αγοράζει τα Ακουστικά (100.0€)
print(shop.sell_product(product2, client))

# 7. Η Σοφία προσπαθεί να ξαναγοράσει το Laptop (εξαντλήθηκε)
print(shop.sell_product(product1, vip))

# 8. Εκτύπωση τελικής κατάστασης
print(shop)
print(client)
print(vip)
print(product1)
print(product2)