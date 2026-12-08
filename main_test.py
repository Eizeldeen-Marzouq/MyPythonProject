import Bookstore_classes as Book

def main():

    print("Welcome to the library management system!")

    book1 = Book.Book("Harry potter", "J.K Rowling", "12345")

    member1 = Book.Member(1, "Sarah", "Sarah@gmail.com")

    library = Book.Library()

    loan1 = Book.Loan(book1, member1, "2026-11-22", "2026-11-29")
    

    library.add_book(book1)
    library.add_member(member1)
    library.add_loans(loan1)
    book1.borrow_book()
    book1.return_book()
    loan1.return_loan("2026-11-22")
    print(loan1.check_if_returned())

    print("--- Library Books ---")
    library.display_books()

    print("--- Library Members ---")
    library.display_members()

    print("--- Library Loans ---")
    library.display_loans()

if __name__ == "__main__":
    main()