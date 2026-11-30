class Show: # Προβολή ταινίας.
  def __init__(self, title, price, seating_capacity):
    self.title = title
    self.price = price
    self.seating_capacity = seating_capacity
    self.seats = seating_capacity # Αρχικά όλες οι θέσεις είναι διαθέσιμες.

  def __str__(self):
    return f"{self.title} - {self.price}$ (Θέσεις που απομένουν {self.seats}/{self.seating_capacity})."

class Viewer:
  def __init__(self, name, money):
    self.name = name
    self.money = money
    self.shows = [] # Λίστα με τις ταινίες που έχει κλείσει.

  def book_ticket(self, show):
    if show.seats > 0 and self.money >= show.price: # Αν υπάρχουν διαθέσιμες θέσεις και το χρηματικό υπόλοιπο επαρκεί για το εισιτήριο.
      show.seats -= 1 # Αφαιρείται μία θέση.
      self.money -= show.price # Αφαιρείται η τιμή του εισιτηρίου.
      self.shows.append(show) # Προστίθεται η ταινία στη λίστα του θεατή.
      return f"Επιτυχής κράτηση θέσης για την ταινία {show.title} από {self.name}."
    else:
      if show.seats <= 0: # Αν δεν υπάρχουν αρκετές θέσεις.
        return f"Δεν υπάρχουν διαθέσιμες θέσεις για την ταινία {show.title}."
      elif self.money < show.price: # Αν το υπόλοιπο δεν επαρκεί για την τιμή του εισιτηρίου.
        return f"{self.name} το υπόλοιπό σου ({self.money}$) δεν επαρκεί για την τιμή του εισιτηρίου της ταινίας {show.title} ({show.price}$)."

  def cancel_book(self, show):
    if show in self.shows: # Ελέγχει αν η προβολή είναι στη λίστα.
      self.shows.remove(show) # Αφαιρείται το εισιτήριο.
      self.money += show.price # Επιστρέφει η τιμή.
      show.seats += 1 # Αυξάνονται κατά μία οι θέσεις.
      return f"Ακύρωση εισιτηρίου ταινίας {show.title} από {self.name}."
    else:
      return f"{self.name} δεν έχεις κλείσει εισιτήριο για την ταινία {show.title}."

  def __str__(self):
    titles = [show.title for show in self.shows]
    return f"{self.name}, λίστα {titles}, διαθέσιμα χρήματα {self.money}$."

show1 = Show("Oppenheimer", 10.0, 2)
show2 = Show("Inception", 8.0, 5)

viewer1 = Viewer("Μαρία", 25.0)
viewer2 = Viewer("Γιώργος", 15.0)

# Η Μαρία κλείνει δύο εισιτήριο για το Oppenheimer.
print(viewer1.book_ticket(show1))
print(viewer1.book_ticket(show1))

# Ο Γιώργος προσπαθεί να κλείσει εισιτήριο για το Oppenheimer.
print(viewer2.book_ticket(show1))

# Η Μαρία προσπαθεί να κλείσει εισιτήριο για το Inception.
print(viewer1.book_ticket(show2))

# Εκτυπώνω το αντικείμενο της Μαρίας και της ταινίας Oppenheimer.
print(viewer1)
print(show1)

# Ο Γιώργος προσπαθεί να ακυρώσει το εισιτήριο για το Oppenheimer.
print(viewer2.cancel_book(show1))

# Η Μαρία ακυρώνει το ένα από τα δύο εισιτήριά της για το Oppenheimer.
print(viewer1.cancel_book(show1))

# Ο Γιώργος κλείνει τώρα επιτυχώς ένα εισιτήριο για το Oppenheimer,
# και η Μαρία κλείνει επιτυχώς ένα εισιτήριο για το Inception.
print(viewer2.book_ticket(show1))
print(viewer1.book_ticket(show2))

# Εκτύπωσε την τελική κατάσταση της Μαρίας, του Γιώργου και των δύο προβολών.
print(viewer1)
print(viewer2)
print(show1)
print(show2)
