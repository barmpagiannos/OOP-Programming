class Room:
  def __init__(self, number, price):
    self.number = number
    self.price = price # Τιμή ανά διανυκτέρευση.
    self.is_free = True # Κατάσταση του δωματίου: ΔΙΑΘΕΣΙΜΟ ή ΚΑΤΕΙΛΗΜΜΕΝΟ.

  def accomodation_cost(self, nights):
    return self.price * nights # Συνολική τιμή για #nights διανυκτερεύσεις.

  def __str__(self):
    return f"Δωμάτιο {self.number} - Απλό - {self.price}$/βραδιά - {"ΔΙΑΘΕΣΙΜΟ" if self.is_free else "ΚΑΤΕΙΛΗΜΜΕΝΟ"}."

class FamilyRoom(Room):
  def __init__(self, number, price, beds):
    super().__init__(number, price)
    self.beds = beds # Τα επιπλέον κρεβάτια του οικογενειακού δωματίου.
    self.extra_price = 15 # Για κάθε επιπλέον κρεβάτι, ανά διανυκτέρευση.

  def accomodation_cost(self, nights):
    return (self.price + self.extra_price * self.beds) * nights

  def __str__(self):
    return f"Δωμάτιο {self.number} - Οικογενειακό ({self.beds} έξτρα κρεβάτια) - {self.price + self.extra_price * self.beds}$/βραδιά - {"ΔΙΑΘΕΣΙΜΟ" if self.is_free else "ΚΑΤΕΙΛΗΜΜΕΝΟ"}."

class Suite(Room):
  def __init__(self, number, price, superprice):
    super().__init__(number, price)
    self.superprice = superprice # Επιπλέον εφαπαξ χρέωση ανεξάρτητα τις βραδιές.

  def accomodation_cost(self, nights):
    return self.price * nights + self.superprice # ΔΙΟΡΘΩΣΗ 4: Προστέθηκε το return.

  def __str__(self):
    return f"Δωμάτιο {self.number} - Σουίτα (εφάπαξ χρεώση: {self.superprice}) - {self.price}$/βραδιά - {"ΔΙΑΘΕΣΙΜΟ" if self.is_free else "ΚΑΤΕΙΛΗΜΜΕΝΟ"}."

class Guest:
  def __init__(self, name, balance):
    self.name = name
    self.balance = balance
    self.room = None # Αναφορά σε ποιο δωμάτιο διαμένει.

  def __str__(self):
    # ΔΙΟΡΘΩΣΗ 5: f-string και self.room.number αντί για + {self.room.name}.
    return f"{self.name} - {self.balance}$ - {"Δεν διαμένει σε κάποιο δωμάτιο" if self.room is None else f"Διαμένει στο δωμάτιο {self.room.number}"}."

class Hotel:
  def __init__(self, name):
    self.name = name
    self.rooms = [] # Λίστα με τα δωμάτια.
    self.revenue = 0 # Ταμείο εσόδων.

  def add_room(self, room):
    if room in self.rooms:
      return f"Το δωμάτιο {room.number} υπάρχει ήδη."
    else:
      self.rooms.append(room)
      return f"Επιτυχής καταχώριση δωματίου {room.number} στο ξενοδοχείο {self.name}."

  def check_in(self, guest, room, nights):
    if nights > 0:
      if room in self.rooms:
        if room.is_free:
          if guest.room is None: # ΔΙΟΡΘΩΣΗ 1: is None αντί για == False.
            cost = room.accomodation_cost(nights) # ΔΙΟΡΘΩΣΗ 2: Πέρασμα του nights.
            if guest.balance >= cost:
              guest.balance -= cost
              self.revenue += cost
              room.is_free = False
              guest.room = room
              # ΔΙΟΡΘΩΣΗ 6: room.number αντί για room.name.
              return f"Επιτυχής άφιξη του {guest.name} στο δωμάτιο {room.number} του ξενοδοχείου {self.name}."
            else: # ΔΙΟΡΘΩΣΗ 3: Προσθήκη των else για μηνύματα απόρριψης.
              return f"Ανεπαρκές υπόλοιπο ({guest.balance}$) για κόστος {cost}$."
          else:
            return f"Ο/Η {guest.name} διαμένει ήδη στο δωμάτιο {guest.room.number}."
        else:
          return f"Το δωμάτιο {room.number} είναι κατειλημμένο."
      else:
        return f"Το δωμάτιο {room.number} δεν ανήκει στο ξενοδοχείο {self.name}."
    else:
      return "Οι διανυκτερεύσεις πρέπει να είναι θετικός αριθμός."

  def check_out(self, guest, room):
    if guest.room is not None and guest.room == room: # Αν διαμένει όντως στο συγκεκριμένο δωμάτιο.
      room.is_free = True
      guest.room = None
      # ΔΙΟΡΘΩΣΗ 6: room.number αντί για room.name.
      return f"Αναχώριση του {guest.name} από το δωμάτιο {room.number} του ξενοδοχείου {self.name}."
    else:
      return f"{guest.name} δεν διαμένει σε κάποιο δωμάτιο."

  def __str__(self):
    return f"{self.name} - {len(self.rooms)} δωμάτια - Συνολικά έσοδα: {self.revenue}."

# 1. Δημιουργία ξενοδοχείου, δωματίων και επισκεπτών
hotel = Hotel("Grand Horizon")

room101 = Room(101, 80.0)
room201 = FamilyRoom(201, 100.0, 2)
room301 = Suite(301, 200.0, 50.0)
room404 = Room(404, 90.0)

guest1 = Guest("Αλέξανδρος", 300.0)
guest2 = Guest("Ειρήνη", 500.0)

# 2. Καταχώρηση δωματίων και έλεγχος διπλοεγγραφής
print(hotel.add_room(room101))
print(hotel.add_room(room201))
print(hotel.add_room(room301))
print(hotel.add_room(room101))

print()

# 3. Check-in σε μη καταχωρημένο δωμάτιο (404)
print(hotel.check_in(guest1, room404, 2))

# 4. Check-in στο οικογενειακό δωμάτιο 201 (ανεπαρκές υπόλοιπο)
print(hotel.check_in(guest1, room201, 3))

# 5. Επιτυχές check-in του Αλέξανδρου στο 101
print(hotel.check_in(guest1, room101, 3))

# 6. Προσπάθεια check-in της Ειρήνης στο κατειλημμένο 101
print(hotel.check_in(guest2, room101, 1))

# 7. Επιτυχές check-in της Ειρήνης στη σουίτα 301
print(hotel.check_in(guest2, room301, 2))

print()

# 8. Εκτύπωση ξενοδοχείου, επισκεπτών και δωματίων
print(hotel)
print(guest1)
print(guest2)
print(room101)
print(room201)
print(room301)

print()

# 9. Check-out του Αλέξανδρου και δεύτερη αποτυχημένη προσπάθεια
print(hotel.check_out(guest1, room101))
print(hotel.check_out(guest1, room101))

print()

# 10. Εκτύπωση τελικής κατάστασης
print(hotel)
print(guest1)
print(room101)