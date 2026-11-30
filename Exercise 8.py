class Employee:
  def __init__(self, name, base_salary):
    self.name = name
    self.base_salary = base_salary

  def calculate_salary(self):
      return self.base_salary

  def __str__(self):
    return f"{self.name} - Απλός Υπάλληλος - Μισθός: {self.calculate_salary()}$."

class Salesman(Employee):
  def __init__(self, name, base_salary, commission):
    super().__init__(name, base_salary)
    self.commission = commission # Ποσοστό % επί των πωλήσεων.
    self.sales = 0 # Πόσες πωλήσεις έκανε σε ευρώ.

  def calculate_salary(self):
    return self.base_salary + (self.commission / 100) * self.sales # Προστίθεται προμήθεια επί της κάθε πώλησης. Ανεβαίνει ο μισθός.

  def make_sale(self, sale):
    if sale > 0: # Αν η πώληση αφορά θετικό ποσό χρημάτων (προφανώς).
      self.sales += sale # Καταγράφεται η πώληση.
      return f"{self.name} - επιτυχής πώληση {sale}$."
    else:
      return f"Η πώληση πρέπει να είναι θετικό νούμερο."

  def __str__(self):
    return f"{self.name} - Πωλητής - Πωλήσεις: {self.sales}$ - Μισθός: {self.calculate_salary()}$."

class Director(Employee):
  def __init__(self, name, base_salary, bonus, department):
    super().__init__(name, base_salary)
    self.bonus = bonus # Το μπόνους σε χρήματα.
    self.department = department

  def calculate_salary(self):
    return self.base_salary + self.bonus

  def __str__(self):
    return f"{self.name} - Διευθυντής - Τμήμα: {self.department} - Μισθός: {self.calculate_salary()}$."

class Company:
  def __init__(self, name, capital):
    self.name = name
    self.capital = capital # Κεφάλαιο εταιρείας για μισθοδοσία.
    self.employees = [] # Λίστα με τους υπαλλήλους.

  def recruitment(self, employee):
    if any(emp.name == employee.name for emp in self.employees):
      return f"Υπάρχει ήδη υπάλληλος με το όνομα {employee.name} στην εταιρεία {self.name}."
    self.employees.append(employee)
    return f"Επιτυχής πρόσληψη {employee.name} στην εταιρεία {self.name}."

  def calculate_payments(self):
    return sum(emp.calculate_salary() for emp in self.employees)

  def payment(self):
    total_payment = self.calculate_payments() # Καλώ τη συνάρτηση υπολογισμού της μισθοδοσίας.
    if self.capital >= total_payment:
      self.capital -= total_payment # Αφαίρεση μισθοδοσίας από το κεφάλαιο της εταιρείας.
      return f"Επιτυχής πληρωμή μισθοδοσίας: {total_payment}$."
    else:
      return f"Το κεφάλαιο της εταιρείας ({self.capital}$) δεν επαρκεί για την κάλυψη της μισθοδοσίας ({total_payment}$)."

  def __str__(self):
    return f"{self.name} - Κεφάλαιο: {self.capital}$ - {len(self.employees)} εργαζόμενοι - Μηνιαίο κόστος μισθοδοσίας: {self.calculate_payments()}$."

company = Company("InnoTech", 5000.0)

employee = Employee("Γιώργος", 1000.0)
salesman = Salesman("Έλενα", 900.0, 10)
director = Director("Κώστας", 1800.0, 500.0, "Πληροφορικής")

# 2. Πρόσλαβε και τους τρεις εργαζομένους στην εταιρεία.
# Στη συνέχεια προσπάθησε να προσλάβεις ξανά τον «Γιώργο» (αποτυγχάνει επειδή υπάρχει ήδη).
print(company.recruitment(employee))
print(company.recruitment(salesman))
print(company.recruitment(director))
print(company.recruitment(employee))

print()

# 3. Προσπάθησε να καταγράψεις μια αρνητική πώληση (-200.0€) στην Έλενα (αποτυγχάνει).
print(salesman.make_sale(-200.0))

# 4. Κατάγραψε δύο έγκυρες πωλήσεις στην Έλενα: μία των 3000.0€ και μία των 2000.0€.
print(salesman.make_sale(3000.0))
print(salesman.make_sale(2000.0))

print()

# 5. Εκτύπωσε την κατάσταση της εταιρείας και καθενός από τους τρεις εργαζομένους
# (μέσω βρόχου επανάληψης ή μεμονωμένα).
print(company)
for emp in [employee, salesman, director]:
  print(emp)

print()

# 6. Δώσε εντολή να εκτελεστεί η πληρωμή της μισθοδοσίας (ολοκληρώνεται επιτυχώς,
# αφού το συνολικό κόστος είναι 4700.0€ και το κεφάλαιο 5000.0€).
print(company.payment())

print ()

# 7. Δώσε ξανά εντολή να εκτελεστεί η πληρωμή της μισθοδοσίας (αποτυγχάνει,
#αφού πλέον απομένουν μόνο 300.0€ στο κεφάλαιο).
print(company.payment())

print()

# 8. Εκτύπωσε την τελική κατάσταση της εταιρείας.
print(company)
