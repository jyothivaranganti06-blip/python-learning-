
class Book:      #class is a blueprint  for creating objects
    def __init__(self,title,author,availability): #__init__ is python constructor method. it runs automatically when a object is created
        self.title=title  #stores the book title in the object's attribute
        self.author=author #stores author name
        self.availability=availability #stores availability status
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
            print("Book borrowed sucessfully!!!!")
        else:
            print("Book is already borrowed")
    def return_book(self):
        if not self.availability:
            self.availability=True
            print("Book returned successfully")
        else:
            print("Book is already available")
class Library:
    def __init__(self):
        self.members=[]
        self.books=[]
    def register_member(self,member):
        for m in self.members:
            if m.id==member.id:
                print("member id alreadt exist")
                return
        self.members.append(member)
        print("member registered sucessfully")

    def display_members(self):
        for member in self.members:
            print("member id:",member.id)
            print("member name:",member.name)
    def add_book(self,book):
        self.books.append(book)
        print("book added secessfully")
    def display_books(self):
        if not self.books:
            print("no books inlibrary")
            return
        for book in self.books:
            book.display_details()  #function calling
    def search_book(self,title):
        for book in self.books:
            print("checking",book.title)
            if book.title.lower()==title.lower():
                print("book found")
                book.display_details()
                return
        print("book is not found")
    def remove_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                if book.availability==False:
                    print("cannot remove the book it is borrowed")
                else:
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
        found=False
        for book in self.books:
            if book.title.lower()==title.lower():
                book.display_details()
                found=True
        if not found:
            print("no available books")
class Member:
    def __init__(self,id,name):
        self.id=id
        self.name=name
        self.borrowed_books=[]
    def borrow_books(self,title,lib):
        for book in lib.books:
          if book.title.lower()==title.lower():
            if book.availability==False:
              print("book is borrowed")
            else:
              book.borrow_book()
              self.borrowed_books.append(book) 
              print("book is added to the member's borrowed list")
            return
        print("book not found")
   
    def return_book(self,title):
            for book in self.borrowed_books:
               if book.title.lower()==title.lower():
                   book.return_book()
                   self.borrowed_books.remove(book)
                   print("book remove from the member's list sucessfully")
                   
                   return 
            print("book not found in member's list")   
    def display_borrowed_books(self):
        print("member:",self.name)
        print("borrowed books:")
        if not self.borrowed_books:
            print("no borrowed books")
            return
        for book in self.borrowed_books:
            print(book.title)  
lib=Library()

while True:
    print("\n=========== Library Management Ssystem =============")
    print("1. Add Book")
    print("2. Display Book")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Available Books")
    print("8. Count Books")
    print("9. register member")
    print("10. display member borrowed books")
    print("11. Exit")

    choice = input("Enter your Choice: ")
    if choice=='1':
        print("Add Book selected")
        title=input("Enter book title: ").strip() # strip is used to remove white spaces
        author=input("Enter author name: ").strip()
        if not title or not author:
            print("Title and Author name cannot be empty")
        else:
            duplicate=False
                
            for book in lib.books:
               if book.title.lower()==title.lower():
                duplicate=True
                break
            if duplicate:
                print("book already exists")
            else:
                book=Book(title,author,True)
                lib.add_book(book)
    elif choice=='2':
        print("Display Book selected")
        lib.display_books()
    elif choice=='3':
        print("Search Book selected")
        title=input("Enter the title of book: ")
        lib.search_book(title)
    elif choice=='4':
        print("Remove Book selected")
        title=input("enter the title: ")
        lib.remove_book(title)
    elif choice=='5':
        print("Borrow Book selected")
        member_id=int(input("enter the id:"))
        title=input("enter the title: ").strip()
        for member in lib.members:
            if member.id==member_id:
                member.borrow_books(title,lib)
                break
            else:
                print("member not found")
    elif choice=='6':
        print("Return Book selected")
        member_id=int(input("enter the id: "))
        title=input("enter the title: ")
        for member in lib.members:
            if member.id==member_id:
                member.return_book(title)
                break
            else:
                print("member not found")
    elif choice=='7':
        print("Available Books selected")
        title=input("enter the title: ")
        lib.available_book(title)
    elif choice=='8':
        print("Count Books selected")
        lib.count_books()
    elif choice=='9':
        name=input("enter your name: ")
        id=int(input("enter your id: "))
        m1=Member(id,name)
        lib.register_member(m1)
    elif choice=='10':
        lib.display_members()
                
    elif choice=='11':
        print("Thank you for using Library Management System")
        break

    else:
        print("invalid choice. please try again")
