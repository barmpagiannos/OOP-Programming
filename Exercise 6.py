class Station:
  def __init__(self, name, price):
    self.name = name
    self.price = price

class Passenger:
  def __init__(self, name, money):
    self.name = name
    self.money = money
    self.ticket_counter = 0 # Μετρητής αχρησιμοποίητων εισιτηρίων.
    self.on_platform = False # Δείχνει αν πέρασε το τουρνικέ και βρίσκεται στην αποβάθρα.

  def buy_ticket(self, station):
    # Ελέγχω αν ο επιβάτης έχει αρκετά χρήματα για αγορά εισιτηρίου από τον σταθμό.
    if self.money >= station.price: # station αντικείμενο του Station, για πρόσβαση στη μεταβλητή price.
      self.money -= station.price # Αφαιρείται η τιμή του εισιτηρίου από το υπόλοιπο.
      self.ticket_counter += 1 # Συν ένα εισιτήριο.
      return f"Επιτυχής αγορά εισιτηρίου από {self.name}.\n"
    else:
      return f"Ανεπαρκές υπόλοιπο {self.name}.\n"

  def board(self): # Συνάρτηση για την επιβίβαση στην αποβάθρα.
    # Αν είσαι στην αποβάθρα και δώσεις το εισιτήριο στον άλλο για να μπει κι αυτός, δεν θα το επιτρέψει το σύστημα.
    if self.on_platform:
      return f"Ο επιβάτης {self.name} βρίσκεται ήδη στην αποβάθρα.\n"
    else:
      if self.ticket_counter >= 1: # Έχει στη κατοχή τουλάχιστον ένα εισιτήριο.
        self.ticket_counter -= 1
        self.on_platform = True
        return f"Επιτυχής διεύλευση επιβάτη {self.name}.\n"
      else:
        return f"Ο επιβάτης {self.name} δεν έχει εισιτήριο.\n"

  def __str__(self):
    return f"{self.name} (Υπόλοιπο: {self.money}) - {self.ticket_counter} αχρησιμοποίητα εισιτήρια.\n"

class Train:
  def __init__(self, id, capacity):
    self.id = id
    self.capacity = capacity # Χωρητικότητα βαγονιού.
    self.passengers = [] # Πόσοι επιβάτες είναι επιβιβασμένοι στο βαγόνι.

  def board(self, passenger): # Συνάρτηση για την επιβίβαση του passenger στο βαγόνι.
    if passenger.on_platform and len(self.passengers) < self.capacity: # Αν ο επιβάτης έχει επιβιβαστεί στην αποβάθρα
                                                                      # ΚΑΙ υπάρχει χώρος στο βαγόνι.
      self.passengers.append(passenger) # Προσθήκη του αντικειμένου passenger στη λίστα.
      passenger.on_platform = False # Παύει να βρίσκεται στην αποβάθρα. Για να ξανακόψει εισιτήριο.
      return f"Επιτυχής επιβίβαση {passenger.name} στο βαγόνι {self.id}.\n"
    elif passenger.on_platform == False:
      return f"{passenger.name} για να επιβιβαστείς πρέπει πρώτα να βρίσκεσαι στην αποβάθρα.\n"
    elif len(self.passengers) >= self.capacity:
      return f"{passenger.name}, η επιβίβαση απέτυχε. Βαγόνι πλήρες.\n"

  def disembark(self, passenger): # Συνάρτηση αποβίβασης από το βαγόνι.
    if passenger in self.passengers: # Ελέγχω αν βρίσκεται όντως μέσα στο βαγόνι.
      # Αν ναι:
      self.passengers.remove(passenger) # Αφαίρεση επιβάτη από τη λίστα επιβαινόντων.
      return f"Αποβίβαση {passenger.name} από το βαγόνι {self.id}.\n"
    else:
      return f"{passenger.name} δεν έχει επιβιβαστεί.\n"

  def __str__(self):
    return f"Βαγόνι [{self.id}] : Επιβάτες {len(self.passengers)}/{self.capacity}.\n"

#######
station = Station("Σταθμός Βενιζέλου", 1.5)
train = Train("Βαγόνι Α1", 1)
passenger1 = Passenger("Άννα", 4.0)
passenger2 = Passenger("Πέτρος", 1.0)
passenger3 = Passenger("Δημήτρης", 5.0)

# Ο Πέτρος προσπαθεί να αγοράσει εισιτήριο στον σταθμό (αποτυγχάνει λόγω υπολοίπου).
print(passenger2.buy_ticket(station))

# Η Άννα αγοράζει δύο εισιτήρια στον σταθμό (με δύο διαδοχικές κλήσεις) και ο Δημήτρης αγοράζει ένα εισιτήριο.
print(passenger1.buy_ticket(station))
print(passenger1.buy_ticket(station))
print(passenger3.buy_ticket(station))

# Ο Πέτρος προσπαθεί να περάσει από το τουρνικέ (αποτυγχάνει επειδή δεν έχει εισιτήριο).
print(passenger2.board())

# Η Άννα προσπαθεί να επιβιβαστεί απευθείας στο βαγόνι χωρίς να έχει περάσει το τουρνικέ (αποτυγχάνει).
print(train.board(passenger1))

# Η Άννα περνάει από το τουρνικέ και στη συνέχεια προσπαθεί να ξαναπεράσει το τουρνικέ
# ενώ βρίσκεται ήδη στην αποβάθρα (η δεύτερη προσπάθεια αποτυγχάνει).
print(passenger1.board())
print(passenger1.board())

# Η Άννα επιβιβάζεται επιτυχώς στο βαγόνι.
print(train.board(passenger1))

# Ο Δημήτρης περνάει επιτυχώς από το τουρνικέ, αλλά όταν προσπαθεί να επιβιβαστεί στο βαγόνι
# αποτυγχάνει επειδή το βαγόνι είναι γεμάτο.
print(passenger3.board())
print(train.board(passenger3))

# Εκτύπωσε το βαγόνι, την Άννα και τον Δημήτρη.
print(train)
print(passenger1)
print(passenger3)

# Η Άννα αποβιβάζεται από το βαγόνι και αμέσως μετά ο Δημήτρης επιβιβάζεται επιτυχώς σε αυτό.
print(train.disembark(passenger1))
print(train.board(passenger3))

# Εκτύπωσε την τελική κατάσταση του βαγονιού και του Δημήτρη.
print(train)
print(passenger3)