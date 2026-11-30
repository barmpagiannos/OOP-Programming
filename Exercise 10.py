class Package:
  def __init__(self, ID, weight):
    self.ID = ID # Μοναδικός κωδικός παρακολούθησης.
    self.weight = weight # Το βάρος του δέματος σε κιλά.
    self.is_delivered = False # Αν το δέμα παραδόθηκε ή όχι.

  def __str__(self):
    return f"{self.ID} - {self.weight} κιλά - {"Παραδομένο" if self.is_delivered else "Σε αναμονή"}."

class Truck:
  def __init__(self, ID, load):
    self.ID = ID # Αριθμός κυκλοφορίας.
    self.load = load # Μέγιστο επιτρεπόμενο βάρος φορτίου σε κιλά.
    self.packages = [] # Λίστα με τα δέματα που μεταφέρει.

  def calculate_weight(self):
    return sum(package.weight for package in self.packages) # Αθροίζει τα βάρη των δεμάτων.

  def add_package(self, package):
    if package.is_delivered:
      return f"Το δέμα {package.ID} έχει ήδη παραδοθεί."
    elif package in self.packages:
      return f"Το δέμα {package.ID} είναι ήδη φορτωμένο."
    elif package.weight + self.calculate_weight() <= self.load:
      self.packages.append(package)
      return f"Το δέμα {package.ID} φορτώθηκε επιτυχώς."
    else:
      return f"Το δέμα {package.ID} κάνει το φορτίο απαγορευτικό."

  def __str__(self):
    return f"{self.ID} - {len(self.packages)} φορτωμένα δέματα - {self.calculate_weight()}/{self.load} κιλά."

class DeliveryMan:
  def __init__(self, name, truck):
    self.name = name
    self.truck = truck # Το φορτηγάκι που του έχει ανατεθεί.
    self.delivers = 0 # Επιτυχημένες παραδόσεις.

  def deliver(self, package):
    if package in self.truck.packages: # Αν το δέμα βρίσκεται στο φορτηγάκι του διανομέα.
      self.truck.packages.remove(package)
      package.is_delivered = True # Παραδομένο.
      self.delivers += 1
      return f"Επιτυχής παράδοση δέματος {package.ID} από {self.name}."
    else:
      return f"Το δέμα {package.ID} δεν βρίσκεται στο όχημα {self.truck.ID}."

  def __str__(self):
    return f"{self.name} - {self.truck.ID} - {self.delivers} παραδόσεις."

###
truck = Truck("ΙΚΑ-1234", 20.0)
package1 = Package("PKG-01", 8.0)
package2 = Package("PKG-02", 10.0)
package3 = Package("PKG-03", 5.0)
deliveryman = DeliveryMan("Μάριος", truck)

# 2. Φόρτωσε στο φορτηγάκι τα δέματα «PKG-01» και «PKG-02» (ολοκληρώνονται επιτυχώς, συνολικό βάρος 18.0 κιλά).
print(truck.add_package(package1))
print(truck.add_package(package2))
print()

# 3. Προσπάθησε να φορτώσεις ξανά το «PKG-01» (αποτυγχάνει επειδή είναι ήδη φορτωμένο).
print(truck.add_package(package1))
print()

# 4. Προσπάθησε να φορτώσεις το «PKG-03» (αποτυγχάνει επειδή 18.0 + 5.0 = 23.0 κιλά ξεπερνούν το όριο των 20.0 κιλών).
print(truck.add_package(package3))
print()

# 5. Εκτύπωσε την κατάσταση του φορτηγού και του Μάριου.
print(truck)
print(deliveryman)
print()

# 6. Ο Μάριος προσπαθεί να παραδώσει το «PKG-03» (αποτυγχάνει επειδή δεν βρίσκεται στο φορτηγάκι).
print(deliveryman.deliver(package3))
print()

# 7. Ο Μάριος παραδίδει επιτυχώς το «PKG-01» (το βάρος στο φορτηγάκι πέφτει στα 10.0 κιλά).
print(deliveryman.deliver(package1))
print()

# 8. Φόρτωσε τώρα το «PKG-03» στο φορτηγάκι (ολοκληρώνεται επιτυχώς, αφού 10.0 + 5.0 = 15.0 κιλά).
print(truck.add_package(package3))
print()

# 9. Προσπάθησε να φορτώσεις το ήδη παραδομένο «PKG-01» ξανά στο φορτηγάκι (αποτυγχάνει επειδή έχει ήδη παραδοθεί).
print(truck.add_package(package1))
print()

# 10. Εκτύπωσε την τελική κατάσταση του φορτηγού, του Μάριου και του δέματος «PKG-01».
print(truck)
print(deliveryman)
print(package1)
print()
