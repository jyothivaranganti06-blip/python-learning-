class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
        print("book added secessfully")
    def display_books(self):
        for book in self.books:
            book.display_details()
    def search_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                print("book found")
                book.display_details()
            else:
                print("book is not found")
    def remove_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                self.books.remove(book)
                book.display_details()
                print("book removed successfully")
                return
        print("book not found")

    def count_books(self):
        total=len(self.books)
        available=0
        borrowed=0
        for book in self.books:
            if book.availability==True:
                available+=1
            else:
                borrowed+=1
        print("total books:",total)
        print("available books:",available)
        print("borrowed books:",borrowed)
                
    def available_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                book.display_details()
class Book:
    def __init__(self,title,author,availability): #__init__ is python constructor method. it runs automatically when a object is created
        self.title=title
        self.author=author
        self.availability=availability
    def display_details(self):
        print("Book:",self.title)
        print("Author:",self.author)
        if self.availability is True:
          print("Available")
        else:
            print("not available")
    def borrow_book(self):
        if self.availability:
            self.availability=False
            print("Book borrowed sucessfully")
        else:
            print("Book is already borrowed")
    def return_book(self):
        if self.availability:
            self.availability=True
            print("Book returned successfully")
        else:
            print("Book is already available")
    def search_book(self,title):
        if self.title.lower()==title.lower():
            print("book found")
        else:
            print("book not found")
b1=Book("python","james",True)
# b1.borrow_book()
# b1.display_details()
# b1.borrow_book()
# b1.return_book()
# b1.display_details()
# b1.return_book()
# b1.search_book("python")

b2=Book("java","james gosling",True)

# b2.borrow_book()
# b2.display_details()

# b2.borrow_book()

# b2.return_book()
# b2.display_details()

# b2.return_book()
# b2.search_book('java')
b3=Book("c","dennis ritchie",True)

lib=Library()
lib.add_book(b1)
lib.add_book(b2)
lib.add_book(b3)
lib.display_books()

lib.search_book("python")
lib.search_book("java")

#lib.remove_book("java")
b2.borrow_book()
lib.display_books()
lib.count_books()