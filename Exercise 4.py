class Book:
  def __init__(self, title, author):
    self.title = title
    self.author = author
    self.is_rented = False # True: ΔΑΝΕΙΣΜΕΝΟ, False: ΔΙΑΘΕΣΙΜΟ.

  def __str__(self):
    return f"{self.title}, {self.author} [{"ΔΑΝΕΙΣΜΕΝΟ" if self.is_rented else "ΔΙΑΘΕΣΙΜΟ"}.]"

class Member:
  MAX_BOOKS = 2

  def __init__(self, name):
    self.name = name
    self.books = [] # Λίστα με τα δανεισμένα βιβλία. Εδώ θα αποθηκεύονται αντικείμενα.

  def rent(self, book):
    if book.is_rented: # Αν το βιβλίο είναι ΔΑΝΕΙΣΜΕΝΟ.
      return f"Το βιβλίο {book.title} είναι ΔΑΝΕΙΣΜΕΝΟ."
    else: # Αν το βιβλίο είναι ΔΙΑΘΕΣΙΜΟ.
      if len(self.books) >= Member.MAX_BOOKS: # Αν έφτασε το όριο των δύο βιβλίων.
        return f"{self.name} έφτασες το όριο των 2 βιβλίων."
      else:
        book.is_rented = True # Το βιβλίο δανείζεται.
        self.books.append(book) # Αποθηκεύεται στη λίστα με τα δανεισμένα.
        return f"{self.name} δανείστηκε το βιβλίο {book.title}."

  def return_book(self, book):
    if book in self.books: # Ελέγχω αν το βιβλίο βρίσκεται στα δανεισμένα αυτού του μέλους.
      # Αν ναι:
      self.books.remove(book) # Το αφαιρώ από τη λίστα με τα δανεισμένα.
      book.is_rented = False # Το κάνω διαθέσιμο.
      return f"Το βιβλίο {book.title} επιστράφηκε από {self.name}."
    else: # Αν το μέλος δεν έχει δανειστεί το βιβλίο.
      return f"Το μέλος {self.name} δεν έχει δανειστεί το βιβλίο {book.title}."

  def __str__(self):
    return f"{self.name} (Βιβλία: {len(self.books)}/2)."

book1 = Book("Ο Μικρός Πρίγκιπας", "Antoine de Saint-Exupéry")
book2 = Book("1984", "George Orwell")
book3 = Book("Ο Αλχημιστής", "Paulo Coelho")

member1 = Member("Ελένη")
member2 = Member("Κώστας")

print(member1.rent(book1))
print(member1.rent(book2))
print(member2.rent(book2))

print(member1.rent(book3))

print(member1)
print(book2)

print(member2.return_book(book1))

print(member1.return_book(book2))
print(member2.rent(book2))

print(member1)
print(member2)
print(book2)
