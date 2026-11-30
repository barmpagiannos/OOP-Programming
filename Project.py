class Character:
  def __init__(self, name, max_hp, attack_power):
    self.name = name
    self.max_hp = max_hp # Μέγιστοι πόντοι ζωής.
    self.hp = max_hp # Τρέχοντες πόντοι ζωής. Αρχικά ίσο με max_hp.
    self.attack_power = attack_power # Βασική δύναμη επίθεσης.

  def is_alive(self): # Ελέγχει αν είναι ζωντανός.
    return True if self.hp > 0 else False # Επιστρέφει True αν hp > 0, αλλιώς False.

  def take_damage(self, damage): # Δέχεται ζημιά χωρίς το hp να πέφτει κάτω από 0.
    self.hp = max(0, self.hp - damage)

  def attack(self, enemy):
    enemy.take_damage(self.attack_power) # Αφαιρείται από το hp του αντιπάλου το attack_power.
    return f"Ο/Η {self.name} επιτίθεται στον/στην {enemy.name} για {self.attack_power} ζημιά! ({enemy.name} HP: {enemy.hp}/{enemy.max_hp})"

  def __str__(self):
    return f"{self.name} [HP: {self.hp}/{self.max_hp}]"


class Hero(Character):
  def __init__(self, name, max_power, attack_power):
    super().__init__(name, max_power, attack_power)
    self.level = 1 # Επίπεδο εμπειρίας. Αρχικά 1.
    self.xp = 0 # Πόντοι εμπειρίας. Αρχικά 0.
    self.potions = 2 # Φίλτρα θεραπείας. Αρχικά 2.

  def get_potion(self): # Αν έχει τουλάχιστον ένα potion.
    if self.potions >= 1:
      self.hp = min(self.max_hp, self.hp + 35) # Αναπληρώνει 35 πόντους ζωής, χωρίς να ξεπερνά το max_hp.
      self.potions -= 1 # Αφαιρείται ένα φίλτρο θεραπείας.
      return f"Ο/Η {self.name} ήπιε φίλτρο θεραπείας (+35 HP)! (HP: {self.hp}/{self.max_hp}, Φίλτρα: {self.potions})"
    else:
      return f"Δεν έχεις φίλτρα θεραπείας."

  def gain_xp(self, xp):
    self.xp += xp # Οι πόντοι xp προστίθενται στους υπάρχοντες.
    if self.xp >= 100: # Όταν τα xp φτάνουν ή ξεπερνούν τα 100.
      self.level += 1 # Ο ήρωας ανεβαίνει ένα επίπεδο.
      self.xp -= 100 # Αφαιρούνται 100 xp.
      self.max_hp += 20 # Οι μέγιστοι πόντοι ζωής αυξάνονται κατά 20.
      self.hp = self.max_hp # Θεραπεύεται πλήρως.
      self.attack_power += 5 # Η δύναμη επίθεσης αυξάνονται κατά 5.
      return f"LEVEL UP! Ο/Η {self.name} ανέβηκε στο επίπεδο {self.level}! (Max HP: {self.max_hp}, Επίθεση: {self.attack_power})"
    return f"(Συνολικό XP: {self.xp}/100)"

  def __str__(self):
    return f"{self.name} [{self.__class__.__name__} - Level {self.level}] | HP: {self.hp}/{self.max_hp} | Επίθεση: {self.attack_power} | XP: {self.xp}/100 | Φίλτρα: {self.potions}"


class Warrior(Hero):
  def __init__(self, name, max_power, attack_power):
    super().__init__(name, max_power, attack_power)
    self.state = "Normal" # Κατάσταση επίθεσης. Κανονική ή Οργή. Αρχικά Κανονική.

  def attack(self, enemy):
    if self.hp < self.max_hp / 2: # Αν οι τρέχοντες πόντοι ζωής πέσουν κάτω από το μισό των μέγιστων πόντων.
      self.state = "Rage" # Μπαίνει σε κατάσταση οργής.
    else:
      self.state = "Normal" # Επιστρέφει σε κανονική κατάσταση αν θεραπευτεί.

    if self.state == "Rage": # Αν η κατάσταση είναι Rage.
      damage = self.attack_power + 10
      enemy.take_damage(damage)
      return f"[ΟΡΓΗ!] Ο/Η {self.name} επιτίθεται στον/στην {enemy.name} για {damage} ζημιά! ({enemy.name} HP: {enemy.hp}/{enemy.max_hp})"
    else:
      return super().attack(enemy) # Κανονική επίθεση από τη γονική κλάση.


class Mage(Hero):
  def __init__(self, name, max_power, attack_power, max_mana=60):
    super().__init__(name, max_power, attack_power)
    self.max_mana = max_mana # Μέγιστη ενέργεια μαγείας.
    self.mana = max_mana # Ενέργεια μαγείας. Αρχικά μέγιστη.

  def attack(self, enemy):
    if self.mana >= 20: # Αν έχει τουλάχιστον 20 mana.
      self.mana -= 20 # Ξοδεύει 20 mana.
      damage = self.attack_power * 2 # Εξαπολύει πύρινη μπάλα προκαλώντας διπλάσια ζημιά.
      enemy.take_damage(damage)
      return f"[ΠΥΡΙΝΗ ΜΠΑΛΑ] Ο/Η {self.name} επιτίθεται στον/στην {enemy.name} για {damage} ζημιά! ({enemy.name} HP: {enemy.hp}/{enemy.max_hp}, Mana: {self.mana}/{self.max_mana})"
    else: # Αν δεν του φτάνει το mana.
      damage = self.attack_power // 2 # Προκαλεί τη μισή ζημιά (ακέραιο μέρος).
      enemy.take_damage(damage)
      self.mana = min(self.max_mana, self.mana + 15) # Ανακτά 15 mana χωρίς να ξεπερνά το max_mana.
      return f"[ΡΑΒΔΙ] Ο/Η {self.name} χτυπά τον/την {enemy.name} για {damage} ζημιά και ανακτά mana! ({enemy.name} HP: {enemy.hp}/{enemy.max_hp}, Mana: {self.mana}/{self.max_mana})"


class Monster(Character):
  def __init__(self, name, max_hp, attack_power, xp_reward):
    super().__init__(name, max_hp, attack_power)
    self.xp_reward = xp_reward # Τα xp που κερδίζει ο ήρωας όταν σκοτώσει το τέρας.


class Dungeon:
  def __init__(self, name, hero):
    self.name = name # Το όνομα του dungeon.
    self.hero = hero # Τον ήρωα που περιέχει το dungeon.
    self.monsters = [] # Μια λίστα με τα τέρατα.

  def add_monster(self, monster):
    self.monsters.append(monster) # Προσθέτει το τέρας monster.

  def start(self):
    print(f"=== Καλώς ήρθατε στο μπουντρούμι: {self.name} ===")

    for monster in self.monsters:
      print(f"\n--- Εμφανίστηκε το τέρας: {monster} ---")

      # Η μονομαχία συνεχίζεται όσο είναι ζωντανοί και ο ήρωας και το τέρας.
      while self.hero.is_alive() and monster.is_alive():
        # 1. Σειρά του ήρωα: πίνει φίλτρο αν έχει <= 40% HP και διαθέσιμα φίλτρα, αλλιώς επιτίθεται.
        if self.hero.hp <= 0.4 * self.hero.max_hp and self.hero.potions > 0:
          print(self.hero.get_potion())
        else:
          print(self.hero.attack(monster))

        # 2. Σειρά του τέρατος: αν επέζησε, ανταποδίδει την επίθεση.
        if monster.is_alive():
          print(monster.attack(self.hero))

      # Έλεγχος αν έπεσε ο ήρωας.
      if not self.hero.is_alive():
        return f"\n=== ΗΤΤΑ! Ο/Η {self.hero.name} νικήθηκε από τον/την {monster.name}! ==="

      # Αν νικήθηκε το τέρας, ο ήρωας παίρνει το XP.
      print(f"Ο/Η {monster.name} νικήθηκε! Ο/Η {self.hero.name} κέρδισε {monster.xp_reward} XP.")
      print(self.hero.gain_xp(monster.xp_reward))

    # Αν τελειώσουν τα τέρατα και τα νικήσει όλα, τερματίζει ο βρόχος με θρίαμβο.
    return f"\n=== ΘΡΙΑΜΒΟΣ! Ο/Η {self.hero.name} καθάρισε το μπουντρούμι {self.name}! ==="


# --- Δοκιμή Παιχνιδιού ---
warrior = Warrior("Βασίλης", 100, 20)
dungeon = Dungeon("Σκοτεινή Άβυσσος", warrior)

goblin = Monster("Goblin", 45, 12, 60)
orc = Monster("Orc", 70, 18, 60)
drake = Monster("Δράκος", 110, 24, 150)

dungeon.add_monster(goblin)
dungeon.add_monster(orc)
dungeon.add_monster(drake)

print(dungeon.start())
print(warrior)