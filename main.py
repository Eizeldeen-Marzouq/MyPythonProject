

import Bookstore_classes as Book

def main():                     #runs the main program and handles user input and output

    print("Welcome to the library management system!")

    library = Book.Library()

    

    file = open("members.txt", "r")       #loads members from the members file
    members = file.readlines()
    file.close()

    for member in members[1:]:
        member_info = member.strip()
        parts = member_info.split(", ")

        new_member = Book.Member(int(parts[0]), parts[1], parts[2], parts[3])
        library.add_member(new_member)
    
    
    
    
    file = open("books.txt", "r")         #loads books and their availability from the books file
    books = file.readlines()
    file.close()
    
    for book in books[1:]:
        book_info = book.strip()
        parts = book_info.split(", ")
        new_book = Book.Book(parts[0], parts[1], parts[2])
        new_book.available = parts[3] == "True"
        library.add_book(new_book)
    
    file = open("loans.txt", "r")         #loads loans from the loans file
    loans = file.readlines()
    file.close()

    for loan in loans[1:]:
        loan_info = loan.strip()
        parts = loan_info.split(", ")

        book = None
        member = None
        for current_book in library.books:
            if current_book.isbn == parts[0]:
                book = current_book

        for current_member in library.members:
            if current_member.member_id == int(parts[1]):
                    member = current_member

        new_loan = Book.Loan(book, member, parts[2], parts[3])
        library.add_loans(new_loan)
        if parts[4] == "None":
            member.borrow_book(book)
        
        if parts[4] != "None":
            new_loan.return_loan(parts[4])

        
    while True:                       #displays the menu and handles user input
        print("1.Display all books")
        print("2.Display all members")
        print("3.Borrow a book")
        print("4.Return a book")
        print("5.Display all loans")
        print("6.check overdue books")
        print("7.Exit")


        
        choice = input("Please choose an option: ")
        
        if choice == "1":
            print("--- Library Books ---")
            library.display_books()
        
        elif choice == "2":
            print("--- Library Members ---")
            library.display_members()

        elif choice == "3":              #finds the member and the book to borrow, then creates a loan
            library.display_members()
            member_id = int(input("Enter the member ID: "))
            chosen_member = None

            for member in library.members:
                if member.member_id == member_id:
                    chosen_member = member
                    break
            if chosen_member == None:
                print("Member not found. Please try again.")
                continue

            library.display_books()

            isbn = input("Enter the ISBN of the book: ")
            chosen_book = None

            for book in library.books:
                if book.isbn == isbn:
                    chosen_book = book
                    break

            if chosen_book == None:
                print("Book not found. Please try again.")
                continue
            
            if chosen_book.check_availbility():         #checks if the book is available
                chosen_book.borrow_book()               #marks the book as borrowed
                chosen_member.borrow_book(chosen_book)  #marks the book as borrowed by the member
                

                file = open("books.txt", "w")
                file.write("Title, Author, ISBN, Available\n")

                for book in library.books:
                        file.write(book.title + ", " + book.author + ", " + book.isbn + ", " + str(book.available) + "\n")

                file.close()
                

                while True:
                    borrow_date = input("Enter the borrow date (DD-MM-YYYY): ")
                    if library.validate_date(borrow_date):
                        break
                    else:
                        print("Invalid date. Please try again.")

                while True:
                    due_date = input("Enter the due date (DD-MM-YYYY): ")
                    if library.validate_date(due_date):
                        break
                    else:
                        print("Invalid date. Please try again.")
                
                loan = Book.Loan(chosen_book, chosen_member, borrow_date, due_date)
                library.add_loans(loan)
                file = open("loans.txt", "w")
                file.write("ISBN, Member ID, Borrow Date, Due Date, Return Date\n")

                for loan in library.loans:
                    file.write(loan.book.isbn + ", " + str(loan.member.member_id) + ", " + loan.borrow_date + ", " + loan.due_date + ", " + str(loan.return_date) + "\n")

                file.close()

                
            else:
                print("This book is already borrowed.")
        
        elif choice == "4":        #handles returning a borrowed book
            library.display_books()

            isbn = input("Enter the ISBN of the book to return: ")
            chosen_book = None

            for book in library.books:
                if book.isbn == isbn:
                    chosen_book = book
                    break

            if chosen_book == None:
                print("Book not found. Please try again.")
                continue
            
            chosen_member = None

            for loan in library.loans:
                if loan.book == chosen_book and loan.check_if_returned() == False:
                    chosen_member = loan.member
                    break
            if chosen_member == None:
                print("This book has not been borrowed.")
                continue
            
            
            chosen_book.return_book()              #changes the book's availability to True
            chosen_member.return_book(chosen_book) #removes the book from the member's borrowed books list
            
            
            while True:
                return_date = input("Enter the return date (DD-MM-YYYY): ")
                if library.validate_date(return_date):
                    break
                else:
                    print("Invalid date. Please try again.")
            for loan in library.loans:
                if loan.book == chosen_book and loan.member == chosen_member and loan.check_if_returned() == False:
                    loan.return_loan(return_date)
                    break

            file = open("loans.txt", "w")
            file.write("ISBN, Member ID, Borrow Date, Due Date, Return Date\n")
            
            for loan in library.loans:
                file.write(loan.book.isbn + ", " + str(loan.member.member_id) + ", " + loan.borrow_date + ", " + loan.due_date + ", " + str(loan.return_date) + "\n")
            
            file.close()

            file = open("books.txt", "w")
            file.write("Title, Author, ISBN, Available\n")

            for book in library.books:
                file.write(book.title + ", " + book.author + ", " + book.isbn + ", " + str(book.available) + "\n")

            file.close()

        
        
        elif choice == "5":
            print("--- loan records ---")
            library.display_loans()
        
        
        
        
        elif choice == "6":      #checks for overdue books and displays them
            
            while True:
                current_date = input("Enter the current date (DD-MM-YYYY): ")
                if library.validate_date(current_date):
                    break
                else:
                    print("Invalid date. Please try again.")            
            library.display_overdue_books(current_date)
        
        
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    main()