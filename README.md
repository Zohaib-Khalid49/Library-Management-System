# Library Management System

A simple command-line Library Management System written in Python. It helps a librarian manage books and members, process borrowing and returns, calculate late fees, and save records locally in CSV files.

## Screenshots

### Main Menu

![Main Menu](screenshots/Screenshot%202026-05-03%20000110.png)

### Book Management

![Book Management](screenshots/Screenshot%202026-05-03%20000132.png)

### Member Management

![Member Management](screenshots/Screenshot%202026-05-03%20000157.png)

### Borrow and Return Flow

![Borrow and Return Flow](screenshots/Screenshot%202026-05-03%20001116.png)

## Features

- Add, update, search, remove, and list available books
- Add, search, and remove library members
- Borrow and return books
- Validate ISBN, CNIC, email, phone, and publication year values
- Enforce a borrowing limit for each member
- Calculate due dates and overdue fines
- Persist books and members in CSV files

## Skills Demonstrated

- Python programming and object-oriented design with classes and properties
- Command-line interface development with menu-driven workflows
- Input validation using regular expressions
- File handling and CSV data persistence with the Python standard library
- Date calculations for due dates and overdue fines
- Error handling with exceptions and user-friendly console messages
- Organizing application logic into models, operations, and persistence functions

## Requirements

- Python 3.10 or later
- No third-party packages are required

## Installation and Setup

1. Clone the repository:

   ```powershell
   git clone https://github.com/Zohaib-Khalid49/Library-Management-System.git
   cd LMS
   ```

2. Confirm that Python is installed:

   ```powershell
   python --version
   ```

3. The included CSV files in `data/` are used automatically. No database or package installation is required.

## How to Run

From the project directory, run:

```powershell
python project.py
```

The application opens an interactive menu in the terminal.

## Menu Options and Workflows

### Main Menu

1. Manage Books
2. Manage Members
3. Borrow a Book
4. Return a Book
5. Exit

### Manage Books

- Add a Book
- Update a Book
- Search a Book
- Remove a Book
- View Available Books

### Manage Members

- Add a Member
- Search a Member
- Remove a Member

### Borrowing Workflow

1. Enter the book ISBN.
2. Enter the member CNIC.
3. The system verifies availability, membership, and the borrowing limit.
4. A due date is assigned when the book is borrowed.

### Return Workflow

1. Enter the book ISBN.
2. Enter the borrowing member's CNIC.
3. The system checks that the member borrowed the book.
4. Any overdue fine is displayed and the book is marked as returned.

## Validation Rules

- ISBN: 13 digits, optionally separated with hyphens, such as `000-00-0000000-0`
- CNIC: 13 digits, optionally separated with hyphens, such as `00000-0000000-0`
- Email: must end in `.edu`, `.com`, `.net`, `.org`, or `.gov`
- Phone: Pakistani mobile format, such as `03XX-XXXXXXX` or `+923XX-XXXXXXX`
- Publication year: two to four numeric digits
- Book titles, author names, categories, and member names cannot be empty

## Borrowing Rules

- Each member can borrow up to 5 books.
- Each borrowed book is due 14 days after the borrowing date.
- Overdue books incur a fine of 50 rupees per day.
- A book cannot be borrowed when it is already unavailable.
- Only the member who borrowed a book can return it.

## Project Structure

```text
LMS/
├── data/
│   ├── books.csv
│   └── members.csv
├── screenshots/
│   ├── Screenshot 2026-05-03 000110.png
│   ├── Screenshot 2026-05-03 000132.png
│   ├── Screenshot 2026-05-03 000157.png
│   └── Screenshot 2026-05-03 001116.png
├── .gitignore
├── project.py
└── README.md
```

## Data Storage

The application stores data locally in `data/books.csv` and `data/members.csv`.

### Book CSV Columns

`title`, `author`, `isbn_no.`, `publication_year`, `category`, `available`, `borrower_id`, and `due_date`

### Member CSV Columns

`name`, `cnic`, `email`, `phone`, and `borrowed_list`

## Known Limitations

- The application is designed for one user running it from a terminal.
- It has no graphical interface, authentication, or multi-user support.
- CSV files are not suitable for concurrent access by multiple users.
- Data changes made during borrowing or returning are saved when the application exits.
- There are currently no automated tests.

## Future Improvements

- Save data immediately after borrowing and returning a book.
- Add automated unit tests for validation and library workflows.
- Separate models, persistence, and command-line interface code into modules.
- Add book and member search filters.
- Replace CSV storage with a database for multi-user support.
- Add logging and more detailed error handling.

## License

This project does not currently include a license. Add a `LICENSE` file before accepting contributions or distributing the project publicly.
