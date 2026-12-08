
from datetime import datetime

class Book:                                      #represents a book in the library
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    def display_info(self):               #displays the details of the book
        print("Title", self.title)
        print("Author", self.author)
        print("Isbn", self.isbn)
        print("Available", self.available)

    def borrow_book(self):      #marks the book as borrowed and unavailable
        if self.available:
            self.available = False
            print("Book borrowed succesfully!")
        else:
            print("This book is currently unavailable.")

    def return_book(self):          #marks the book as returned and available
        self.available = True
        print("Book returned successfully!")

    def check_availbility(self):       #returns the availability status of the book
        return self.available

class Member:               #represents a member of the library
    def __init__(self, member_id, first_name, last_name, email):
        self.member_id = member_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.books_borrowed = []

    def display_info(self):               #displays the details of the member
        print("Member_id", self.member_id)
        print("Name", self.first_name, self.last_name)
        print("Email", self.email)

    
    def borrow_book(self, book):          #adds the book to the member's borrowed books list
        self.books_borrowed.append(book)
        print("Book has been added to borrowed books.")

    def return_book(self, book):      #removes the book from the member's borrowed books list
        if book in self.books_borrowed:
            self.books_borrowed.remove(book)
            print("Book returned successfully!")
        else:
            print("This book has not been borrowed.")

    def view_borrowed_books(self):     #displays the titles of the books borrowed by the member
        for book in self.books_borrowed:
            print(book.title)

class Loan:
    def __init__(self, book, member, borrow_date, due_date):
        self.book = book
        self.member = member
        self.borrow_date = borrow_date
        self.due_date = due_date
        self.return_date = None

    def display_loan(self):           #displays the details of the loan
        print("Book", self.book.title)
        print("Member", self.member.first_name, self.member.last_name)
        print("Borrow date", self.borrow_date)
        print("Due_date", self.due_date)

    def return_loan(self, return_date):     #marks the loan as returned and sets the return date
         self.return_date = return_date
         
    def check_if_returned(self):    #checks if the loan has been returned or not
        if self.return_date == None:
            return False
        else:
            return True

    def check_due_date(self, current_date):       #checks if the book is overdue or not
            if current_date > self.due_date:
                print("This book is overdue.")
            else:
                print("This book is not overdue.")

class Library:           #represents the library and manages the books, members, and loans
    def __init__(self):
        self.books = []
        self.members = []
        self.loans = []

    def add_book(self, book):            #adds a book to the library's collection of books
        self.books.append(book)
        
    def add_member(self, member):        #adds a member to the library's collection of members
        self.members.append(member)
        
    def display_books(self):             #displays all the books in the library's collection
        for book in self.books:
            book.display_info()

    def display_members(self):           #displays all the members in the library
        for member in self.members:
            member.display_info()

    def add_loans(self, loan):           #adds a loan to the library's collection of loans
        self.loans.append(loan)
        
    def display_loans(self):             #displays all the loans in the library's collection
        for loan in self.loans:
            loan.display_loan()

    def display_overdue_books(self, current_date):      #displays all the overdue books in the library's collection of loans
        overdue_found = False

        for loan in self.loans:
            if loan.check_if_returned() == False:
                due_date = datetime.strptime(loan.due_date, "%d/%m/%Y")
                today = datetime.strptime(current_date, "%d/%m/%Y")

                if today > due_date:
                    print("Book:", loan.book.title)
                    print("Member:", loan.member.first_name, loan.member.last_name)
                    print("Due date:", loan.due_date)
                    overdue_found = True

        if overdue_found == False:
            print("There are no overdue books!")    

    def validate_date(self, date_text):              #makes sure the date entered is valid and in the correct format
        try:
            datetime.strptime(date_text, "%d/%m/%Y")
            return True
        except ValueError:
            return False    



    






    


        