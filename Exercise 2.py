class Vehicle:
  def __init__(self, brand, model, daily_rate):
    self.brand = brand
    self.model = model
    self.daily_rate = daily_rate
    self.is_rented = False

  def rent(self):
    if not self.is_rented:
      self.is_rented = True
      print(f"Το {self.brand} {self.model} ενοικιάστηκε.")
    else:
      print(f"Το {self.brand} {self.model} είναι ήδη νοικιασμένο.")

  def return_vehicle(self):
    if self.is_rented:
      self.is_rented = False
      print(f"Το {self.brand} {self.model} επιστράφηκε.")
    else:
      print(f"Το {self.brand} {self.model} δεν είναι νοικιασμένο.")

  def calculate_cost(self, days):
    if days <= 0:
      print("Σφάλμα: Οι ημέρες ενοικίασης πρέπει να είναι θετικός αριθμός.")
      return 0.0
    return self.daily_rate * days

  def __str__(self):
    status = "Ενοικιασμένο" if self.is_rented else "Διαθέσιμο"
    return f"{self.brand} {self.model} - {self.daily_rate}€/ημέρα [{status}]"


class Car(Vehicle):
  def __init__(self, brand, model, daily_rate, seats):
    super().__init__(brand, model, daily_rate)
    self.seats = seats

  def calculate_cost(self, days):
    base_cost = super().calculate_cost(days)
    if days > 0 and self.seats > 5:
      return base_cost + (10 * days)
    return base_cost

  def __str__(self):
    status = "Ενοικιασμένο" if self.is_rented else "Διαθέσιμο"
    return f"{self.brand} {self.model} ({self.seats} θέσεων) - {self.daily_rate}€/ημέρα [{status}]"


class ElectricScooter(Vehicle):
  def __init__(self, brand, model, daily_rate, battery_percent):
    super().__init__(brand, model, daily_rate)
    self.battery_percent = battery_percent

  def rent(self):
    if self.battery_percent < 20:
      print(f"Η μπαταρία του {self.brand} {self.model} ({self.battery_percent}%) δεν επαρκεί.")
    else:
      super().rent()

  def charge(self):
    self.battery_percent = 100
    print(f"Το {self.brand} {self.model} φορτίστηκε πλήρως.")


# Δοκιμή
vehicle = Vehicle("Toyota", "Yaris", 30.0)
car1 = Car("Toyota", "Corolla", 45.0, 5)
car2 = Car("Nissan", "X-Trail", 60.0, 7)
electric_scooter = ElectricScooter("Lime", "Y8", 10.0, 15)

fleet = [vehicle, car1, car2, electric_scooter]

for item in fleet:
  print(item)
  print(f"Κόστος για 3 ημέρες: {item.calculate_cost(3)}€\n")

electric_scooter.rent()
electric_scooter.charge()
electric_scooter.rent()
