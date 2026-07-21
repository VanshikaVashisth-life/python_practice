# write a Book class (title, author, price) with a display() method
class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print(f"Title: {self.title}, Author: {self.author}, Price: {self.price}")

book1 = Book("Ramayana", "Valmikki", 1500 )

book1.display()
Book.display(book1)
