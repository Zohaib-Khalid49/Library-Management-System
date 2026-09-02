# import necessary modules
import sys
import re
import csv
from pathlib import Path
from datetime import date, timedelta

library_fine = 50
borrowing_limit = 5
base_dir = Path(__file__).resolve().parent
data_dir = base_dir / "data"


# Utility functions
# calculating due date by adding 14 days to the current date
def calculate_due_date():
    borrow_day = date.today()
    due_date = borrow_day + timedelta(days=14)
    return due_date


# utility function for calculating late fee based on due date and per day fine
def calculate_late_fee(due_date: date, per_day_fine: int):
    if not due_date:
        return None
    else:
        today = date.today()
        if today > due_date:
            current_date = today - due_date
            fine = current_date.days * per_day_fine
            return fine
        else:
            return 0


# utility function for validating patterns using regular expressions
def validate_pattern(pattern, value):
    if match := re.match(pattern, value):
        return True
    else:
        return False


# Book Class
class Book:
    def __init__(
        self,
        title,
        author,
        isbn,
        p_year,
        category,
        available=True,
        borrower_id=None,
        due_date=None,
    ):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publication_year = p_year
        self.category = category
        self._available = available
        self._borrower_id = borrower_id
        self._due_date = due_date

    # Book Class Properties
    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Enter a valid book title.")
        else:
            self._title = value

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if not value:
            raise ValueError("Enter a valid author name.")
        else:
            self._author = value

    @property
    def isbn(self):
        return self._isbn

    @isbn.setter
    def isbn(self, value):
        pattern = r"^\d{3}(-)?\d{1,2}(-)?\d{7}(-)?\d{1}$"
        if validate_pattern(pattern, value):
            self._isbn = value
        else:
            raise ValueError(
                "Invalid format.\nPlease Enter the required format of isbn number(000-00-0000000-0)"
            )

    @property
    def publication_year(self):
        return self._publication_year

    @publication_year.setter
    def publication_year(self, value):
        value = str(value)
        pattern = r"^\d{2,4}$"
        if validate_pattern(pattern, value):
            self._publication_year = value
        else:
            raise ValueError("Enter a valid publication year.")

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, value):
        if not value:
            raise ValueError("Enter a valid category.")
        else:
            self._category = value

    @property
    def available(self):
        return self._available

    @property
    def borrower_id(self):
        return self._borrower_id

    @property
    def due_date(self):
        return self._due_date

    # Book Class Methods
    def mark_borrowed(self, member_cnic, due_date):
        self._available = False
        self._borrower_id = member_cnic
        self._due_date = due_date

    def mark_returned(self):
        self._available = True
        self._borrower_id = None
        self._due_date = None

    def __str__(self):
        if self._available:
            availability = "Available"
        else:
            availability = "Not available"
        return f"{self._title}\n{self._author}\n{self._isbn}\n{self._publication_year}\n{self._category}\nAvailable in Library: {availability}"


# Member Class
class Member:
    def __init__(self, name, cnic, email, phone, borrowed_list=None):
        self.name = name
        self.cnic = cnic
        self.email = email
        self.phone = phone
        self._borrowed_list = borrowed_list or list()

    # Member Class Properties
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Please enter your name.")
        else:
            self._name = value

    @property
    def cnic(self):
        return self._cnic

    @cnic.setter
    def cnic(self, value):
        pattern = r"^\d{5}(-)?\d{7}(-)?\d{1}$"
        if validate_pattern(pattern, value):
            self._cnic = value
        else:
            raise ValueError(
                "Invalid format.\nPlease Enter the required format of cnic number(00000-0000000-0)"
            )

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        pattern = r"^[\w.-]+@[\w.-]+\.(edu|com|net|org|gov)$"
        if validate_pattern(pattern, value):
            self._email = value
        else:
            raise ValueError("Invalid email.\nPlease enter a valid email.")

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        pattern = r"^(\+92|0)3\d{2}(-)?\d{7}$"
        if validate_pattern(pattern, value):
            self._phone = value
        else:
            raise ValueError(
                "Invalid format.\nPlease enter phone number in this format (03XX-XXXXXXX)."
            )

    def __str__(self):
        return f"{self.name}\n{self.cnic}\n{self.email}\n{self.phone}"

    @property
    def borrowed_list(self):
        return self._borrowed_list

    # Member Class Methods
    def borrow_book(self, isbn):
        if isbn not in self._borrowed_list:
            self._borrowed_list.append(isbn)

    def return_book(self, isbn):
        if isbn in self._borrowed_list:
            self._borrowed_list.remove(isbn)

    def list_borrowed_books(self):
        for book_isbns in self._borrowed_list:
            print(book_isbns)


# Library Class
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    # Library Class Methods
    # add book method
    def add_book(self):
        try:
            title = input("Enter title of the book: ").strip().title()
            author = input("Enter author of the book: ").strip().title()
            isbn = input("Enter ISBN number of the book(000-00-0000000-0): ")
            p_year = input("Enter publication year of the book (YYYY): ")
            category = input("Enter category of the book: ").strip().title()
            book = Book(title, author, isbn, p_year, category)
        except ValueError as e:
            print(f"Error: {e}")
        else:
            if self.search_book(isbn):
                print(f"{book.title} is already present in library.")
            else:
                self.books.append(book)
                print(f"\n{book.title} is added to the library")

    # update book method
    def update_book(self):
        flag = False
        book_isbn = input("Enter ISBN number of the book(000-00-0000000-0): ")
        for i in self.books:
            if i.isbn == book_isbn:
                flag = True
                print("Enter updated values for the book.")
                try:
                    if new_title := input("Enter title of the book: ").strip().title():
                        i.title = new_title
                    if (
                        new_author := input("Enter author of the book: ")
                        .strip()
                        .title()
                    ):
                        i.author = new_author
                    if new_isbn := input(
                        "Enter ISBN number of the book(000-00-0000000-0): "
                    ):
                        duplicate_found = False
                        for j in self.books:
                            if (j is not i) and (new_isbn == j.isbn):
                                print(f"Book with the ISBN {new_isbn} already exists ")
                                duplicate_found = True
                                break
                        if not duplicate_found:
                            i.isbn = new_isbn
                    if new_p_year := input(
                        "Enter publication year of the book (YYYY): "
                    ):
                        i.publication_year = new_p_year
                    if (
                        new_category := input("Enter category of the book: ")
                        .strip()
                        .title()
                    ):
                        i.category = new_category
                except ValueError as e:
                    print(f"Error: {e}")
                else:
                    print("Book updated successfully.")
                    break
        if not flag:
            print(f"Book with the ISBN {book_isbn} does not exist.")

    # search book method
    def search_book(self, book_isbn):
        for i in self.books:
            if i.isbn == book_isbn:
                return i
        return None

    # remove book method
    def remove_book(self):
        flag = False
        book_isbn = input("Enter ISBN number of the book(000-00-0000000-0): ")
        for i in self.books:
            if i.isbn == book_isbn:
                flag = True
                print(f"Book '{i.title}' has been removed.")
                self.books.remove(i)
        if not flag:
            print(f"Book with the {book_isbn} number does not exist.")

    # available books method
    def available_books(self):
        for book in self.books:
            if book.available:
                print(f"{book.title}\n{book.isbn}")

    # add member method
    def add_member(self):
        try:
            name = input("Enter name of the member: ").strip().title()
            cnic = input("Enter CNIC number of the member (00000-0000000-0): ")
            email = input("Enter email of the member: ").strip()
            phone = input("Enter phone number of the member(03XX-XXXXXXX): ")
            member = Member(name, cnic, email, phone)
        except ValueError as e:
            print(f"Error: {e}")
        else:
            if self.search_member(cnic):
                print(f"{member} is already registered.")
                return
            else:
                self.members.append(member)
                print(f"\n{member.name} is registered successfully.")

    # search member method
    def search_member(self, member_cnic):
        for i in self.members:
            if member_cnic == i.cnic:
                return i
        return None

    # remove member method
    def remove_member(self):
        flag = False
        member_cnic = input("Enter CNIC number of the member(00000-0000000-0): ")
        for i in self.members:
            if member_cnic == i.cnic:
                flag = True
                print(f"Member '{i.name}' number has been removed.")
                self.members.remove(i)
        if not flag:
            print(f"Member with the {member_cnic} number does not exist.")

    # process borrow request method
    def process_borrow_request(self, book, member, book_isbn, member_cnic, due_date):
        book.mark_borrowed(member_cnic, due_date)
        member.borrow_book(book_isbn)

    # process return request method
    def process_return_request(self, book, member, book_isbn):
        book.mark_returned()
        member.return_book(book_isbn)

    # borrow book method
    def borrow_book(self, book_isbn, member_cnic):
        book = self.search_book(book_isbn)
        if book == None:
            print(f"Book with the {book_isbn} number does not exist.")
        elif book.available:
            member = self.search_member(member_cnic)
            if member:
                if book.isbn not in member.borrowed_list:
                    if len(member.borrowed_list) < borrowing_limit:
                        due_date = calculate_due_date()
                        self.process_borrow_request(
                            book, member, book_isbn, member_cnic, due_date
                        )
                        print("Book borrowed successfully.")
                    else:
                        print(f"{member.name} has hit the borrowing limit.")
                else:
                    print(f"{member.name} has already borrowed this book.")
            else:
                print(f"Member with the {member_cnic} does not exist.")
        else:
            print(f"Book with the {book_isbn} number is not available right now.")

    # return book method
    def return_book(self, book_isbn, member_cnic):
        book = self.search_book(book_isbn)
        if book == None:
            print(f"Book with the {book_isbn} number does not exist.")
        else:
            if book.available:
                print(f"Book having isbn number {book_isbn} is not borrowed.")
            else:
                member = self.search_member(member_cnic)
                if member:
                    if member_cnic == book.borrower_id:
                        fine = calculate_late_fee(book.due_date, library_fine)
                        if fine == None:
                            print(
                                "This book does not have a due date. Possibly not borrowed."
                            )
                            return
                        if fine > 0:
                            print(
                                f"Please pay fine of {fine} rupees for returning book late."
                            )
                        self.process_return_request(book, member, book_isbn)
                        print("Book returned successfully.")
                    else:
                        print(
                            f"Book with the isbn number {book_isbn} is not borrowed by member with member_id {member_cnic}"
                        )
                else:
                    print(f"Member with the {member_cnic} does not exist.")


# Data Persistence Functions
# save data function for saving books and members data in csv files
def save_data(library):
    try:
        fields = [
            "title",
            "author",
            "isbn_no.",
            "publication_year",
            "category",
            "available",
            "borrower_id",
            "due_date",
        ]
        with open(
            data_dir / "books.csv", mode="w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for book in library.books:
                writer.writerow(
                    {
                        "title": book.title,
                        "author": book.author,
                        "isbn_no.": book.isbn,
                        "publication_year": book.publication_year,
                        "category": book.category,
                        "available": book.available,
                        "borrower_id": book.borrower_id,
                        "due_date": book.due_date,
                    }
                )
    except Exception as e:
        print(f"Error: {e}")

    try:
        fields = ["name", "cnic", "email", "phone", "borrowed_list"]
        with open(
            data_dir / "members.csv", mode="w", newline="", encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            for member in library.members:
                writer.writerow(
                    {
                        "name": member.name,
                        "cnic": member.cnic,
                        "email": member.email,
                        "phone": member.phone,
                        "borrowed_list": (
                            "| ".join(member.borrowed_list)
                            if member.borrowed_list
                            else ""
                        ),
                    }
                )
    except Exception as e:
        print(f"Error: {e}")


# load data function for loading books and members data from csv files
def load_data(library):
    try:
        with open(
            data_dir / "books.csv", mode="r", newline="", encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)
            for b in reader:
                available = str(b.get("available", "True")).strip().lower() in (
                    "true",
                    "1"
                )
                borrower_id = b.get("borrower_id") or None
                due_date = b.get("due_date") or None
                if due_date:
                    try:
                        due_date = date.fromisoformat(due_date)
                    except ValueError:
                        due_date = None
                book = Book(
                    title=b["title"],
                    author=b["author"],
                    isbn=b["isbn_no."],
                    p_year=b["publication_year"],
                    category=b["category"],
                    available=available,
                    borrower_id=borrower_id,
                    due_date=due_date,
                )
                library.books.append(book)
    except Exception as e:
        print(f"Error: {e}")

    try:
        with open(
            data_dir / "members.csv", mode="r", newline="", encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)
            for m in reader:
                borrowed_list = (
                    m["borrowed_list"].split("| ") if m.get("borrowed_list") else []
                )
                member = Member(
                    name=m["name"],
                    cnic=m["cnic"],
                    email=m["email"],
                    phone=m["phone"],
                    borrowed_list=borrowed_list,
                )
                library.members.append(member)
    except Exception as e:
        print(f"Error: {e}")


# Main function
def main():
    library = Library()
    load_data(library)

    while True:
        try:
            print("\n=== Library System ===")
            print("""
        1. Manage Books
        2. Manage Members
        3. Borrow a Book
        4. Return a Book
        5. Exit
            """)
            option = int(input("Choose an Option (1-5):"))
        except ValueError as e:
            print(f"Error :{e}\nPlease enter a number from 1 to 5.")
            continue
        else:
            match option:
                case 1:
                    try:
                        print("""
                            1. Add a Book
                            2. Update a Book
                            3. Search a Book
                            4. Remove a Book
                            5. Available Books
                                """)
                        option1 = int(input("Choose an Option (1-5):"))
                    except ValueError as e:
                        print(f"Error :{e}\nPlease enter a number from 1 to 5.")
                    else:
                        match option1:
                            case 1:
                                library.add_book()
                                save_data(library)
                            case 2:
                                library.update_book()
                                save_data(library)
                            case 3:
                                book_isbn = input(
                                    "Enter ISBN number of the book(000-00-0000000-0): "
                                )
                                book = library.search_book(book_isbn)
                                if book == None:
                                    print(
                                        f"Book with the isbn number {book_isbn} does not exists."
                                    )
                                else:
                                    print(book)
                            case 4:
                                library.remove_book()
                                save_data(library)
                            case 5:
                                library.available_books()
                            case _:
                                print(
                                    "Invalid option.\nPlease enter a number from 1 to 5."
                                )
                case 2:
                    try:
                        print("""
                                1. Add a Member
                                2. Search a Member
                                3. Remove a Member
                                    """)
                        option2 = int(input("Choose an Option (1-3):"))
                    except ValueError as e:
                        print(f"Error :{e}\nPlease enter a number from 1 to 3.")
                    else:
                        match option2:
                            case 1:
                                library.add_member()
                                save_data(library)
                            case 2:
                                member_cnic = input(
                                    "Enter CNIC number of the member (00000-0000000-0): "
                                )
                                member = library.search_member(member_cnic)
                                if member == None:
                                    print(
                                        f"Member with the cnic number {member_cnic} does not exists."
                                    )
                                else:
                                    print(member)
                            case 3:
                                library.remove_member()
                                save_data(library)
                            case _:
                                print(
                                    "Invalid option.\nPlease enter a number from 1 to 3."
                                )
                case 3:
                    book_isbn = input(
                        "Enter ISBN number of the book(000-00-0000000-0): "
                    )
                    member_cnic = input(
                        "Enter CNIC number of the member(00000-0000000-0): "
                    )
                    library.borrow_book(book_isbn, member_cnic)
                case 4:
                    book_isbn = input(
                        "Enter ISBN number of the book(000-00-0000000-0): "
                    )
                    member_cnic = input(
                        "Enter CNIC number of the member(00000-0000000-0): "
                    )
                    library.return_book(book_isbn, member_cnic)
                case 5:
                    save_data(library)
                    sys.exit("Thank you for visting.\nCome again.")
                case _:
                    print("Invalid option.\nPlease enter a number from 1 to 5.")


# Run the main function
if __name__ == "__main__":
    main()
