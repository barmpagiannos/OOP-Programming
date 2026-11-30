class Device:
  def __init__(self, name, watts):
    self.name = name
    self.watts = watts
    self.is_on = False

  def get_current_watts(self):
    if self.is_on: # Αν είναι ON.
      return self.watts
    else: # Αν είναι OFF.
      return 0.0

  def __str__(self):
    return f"{self.name}: [{"ON" if self.is_on else "OFF"}] - {self.get_current_watts()}W"

class DimmableLight(Device):
  def __init__(self, name, watts):
    super().__init__(name, watts)
    self.brightness = 100

  def get_current_watts(self):
    if self.is_on: # Αν είναι ON.
      return self.watts * (self.brightness / 100)
    else: # Αν είναι OFF.
      return 0.0

  def __str__(self):
    return f"{self.name} (Ένταση: {self.brightness}%): [{"ON" if self.is_on else "OFF"}] - {self.get_current_watts()}W"

class SmartPanel:
  def __init__(self, max_watts):
    self.max_watts = max_watts
    self.devices = [] # Η λίστα με τις συσκευές.

  def add_device(self, device):
    if device in self.devices: # Αν συσκευή με το ίδιο όνομα υπάρχει ήδη στη λίστα.
      print(f"Η συσκευή \"{device.name}\" υπάρχει ήδη στον πίνακα.")
    else:
      self.devices.append(device) # Βάζει στη λίστα το αντικείμενο της συσκευής.

  def total_consumption(self):
    total_consumption = 0 # Τοπική μεταβλητή για να μετρήσω την κατανάλωση.
    for device in self.devices:
      total_consumption += device.get_current_watts()
    return total_consumption

  def turn_on(self, device):
    if device.is_on: # Αν η συσκευή είναι ON.
      print(f"Η συσκευή \"{device.name}\" είναι ήδη ανοιχτή.")
    else: # Αν η συσκευή είναι OFF.
      device.is_on = True # Ενεργοποιεί τη συσκευή.
      if self.total_consumption() > self.max_watts: # Αν η συνολική ισχύος είναι μεγαλύτερη από όση μπορεί να αντέξει.
        device.is_on = False
        print("Προειδοποίηση: Υπερφόρωση!")
      else:
        print(f"Η συσκευή {device.name} ενεργοποιήθηκε επιτυχώς.")

  def turn_off(self, device):
    if device.is_on: # Αν η συσκευή είναι ON.
      device.is_on = False # Την κλείνει.
      print(f"Η συσκευή {device.name} απενεργοποιήθηκε επιτυχώς.")
    else:
      print(f"Η συσκευή {device.name} είναι ήδη κλειστή.")

  def set_brightness(self, dimming_light, new_brightness):
    if new_brightness >= 0 and new_brightness <= 100:
      old_brightness = dimming_light.brightness # Αποθηκεύει την παλιά ένταση.
      dimming_light.brightness = new_brightness # Εφαρμόζει προσωρινά τη νέα ένταση.
      if self.total_consumption() > self.max_watts: # Αν ξεπερνάμε την συνολική υποστηριζόμενη ένταση.
        dimming_light.brightness = old_brightness # Επαναφέρουμε την παλιά ένταση.
        print("Προειδοποίηση: Υπερφόρωση!")
      else: # Αλλιώς αλλάζουμε την ένταση.
        print(f"Η ένταση άλλαξε σε {new_brightness}.")
    else:
      print("Η φωτεινότητα πρέπει να είναι μεταξύ 0 και 100.")

  def __len__(self):
    return len(self.devices) # Επιστρέφει το μήκος της λίστας των συσκευών.

  def __str__(self):
      lines = ["--- Κατάσταση Πίνακα Σπιτιού ---"]
      for i, device in enumerate(self.devices, start=1):
        lines.append(f"{i}. {device}")
      lines.append(f"Συνολικό φορτίο: {self.total_consumption()}W / {self.max_watts}W")
      return "\n".join(lines)

#######
# 1. Δημιουργία πίνακα και συσκευών
panel = SmartPanel(2500.0)

heater = Device("Θερμοσίφωνας", 2200.0)
microwave = Device("Φούρνος Μικροκυμάτων", 1000.0)
chandelier = DimmableLight("Πολυέλαιος", 400.0)

# 2. Σύνδεση συσκευών και έλεγχος διπλοεγγραφής
panel.add_device(heater)
panel.add_device(microwave)
panel.add_device(chandelier)
panel.add_device(heater)  # Θα αποτύχει

print(f"Πλήθος συσκευών: {len(panel)}\n")

# 3. Ενεργοποίηση συσκευών και έλεγχος ορίου
panel.turn_on(heater)
panel.turn_on(microwave)  # Θα μπλοκαριστεί (2200 + 1000 > 2500)

# 4. Ρύθμιση έντασης φωτιστικού και έλεγχος ορίου
panel.set_brightness(chandelier, 150)  # Σφάλμα (εκτός ορίων 0-100)
panel.set_brightness(chandelier, 50)   # Επιτυχία (50%)
panel.turn_on(chandelier)              # Επιτυχία (2200 + 200 = 2400W <= 2500W)
panel.set_brightness(chandelier, 100)  # Θα μπλοκαριστεί (2200 + 400 = 2600W > 2500W)

# 5. Εκτύπωση κατάστασης πίνακα
print(f"\n{panel}\n")

# 6. Απενεργοποίηση θερμοσίφωνα και ενεργοποίηση των υπολοίπων
panel.turn_off(heater)
panel.turn_on(microwave)
panel.set_brightness(chandelier, 100)

print(f"Τρέχουσα συνολική κατανάλωση: {panel.total_consumption()}W")