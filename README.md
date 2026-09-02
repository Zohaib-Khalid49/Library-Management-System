# Library Management System

A command-line library management application written in Python. It manages books and members, supports borrowing and returning books, calculates overdue fines, and stores records in CSV files.

## Screenshots

### Main Menu

![Main Menu](screenshots/Screenshot%202026-05-03%20000110.png)

### Book Management

![Book Management](screenshots/Screenshot%202026-05-03%20000132.png)

### Member Management

![Member Management](screenshots/Screenshot%202026-05-03%20000157.png)

### Application Output

![Application Output](screenshots/Screenshot%202026-05-03%20001116.png)

## Features

- Add, update, search, remove, and list available books
- Add, search, and remove library members
- Borrow and return books using ISBN and member CNIC
- Validate ISBN, CNIC, email, phone, and publication year values
- Enforce a borrowing limit for each member
- Calculate due dates and overdue fines
- Persist books and members in CSV files

## Skills Demonstrated

- Python programming and object-oriented design with classes and properties
- Command-line interface development with menu-driven workflows
- Input validation using regular expressions
- File handling and CSV data persistence using the Python standard library
- Date calculations for due dates and overdue fines
- Exception handling and user-friendly console error messages
- Organizing application logic into models, operations, and persistence functions

## Requirements

- Python 3.10 or later
- No third-party packages are required

## Installation and Setup

1. Clone the repository:

   ```powershell
   git clone https://github.com/Zohaib-Khalid49/Library-Management-System.git
   cd Library-Management-System
   ```

2. Confirm that Python is installed:

   ```powershell
   python --version
   ```

3. The application uses only Python's standard library, so no package installation or virtual environment is required.

## How to Run

From the repository root, run:

```powershell
python project.py
```

The application opens an interactive menu in the terminal. Data is loaded from and saved to the CSV files in the `data/` directory.

## Menu Options and Workflows

### Main Menu Options

1. **Manage Books**
2. **Manage Members**
3. **Borrow a Book**
4. **Return a Book**
5. **Exit**

### Manage Books

- Add a book
- Update a book
- Search for a book by ISBN
- Remove a book
- View available books

### Manage Members

- Add a member
- Search for a member by CNIC
- Remove a member

### Borrow and Return

To borrow or return a book, enter the book's ISBN and the member's CNIC when prompted. The application checks availability, membership, and borrowing rules before completing the operation.

## Validation Rules

- ISBN must contain 13 digits, with optional hyphens, such as `000-00-0000000-0`.
- CNIC must contain 13 digits, with optional hyphens, such as `00000-0000000-0`.
- Email must use an accepted domain ending in `.edu`, `.com`, `.net`, `.org`, or `.gov`.
- Phone numbers must use the Pakistani mobile format, such as `03XX-XXXXXXX` or `+92XXXXXXXXXX`.
- Publication years must contain 2 to 4 digits.
- Book titles, authors, categories, member names, and other required fields cannot be empty.

## Borrowing Rules

- Each member can borrow up to 5 books.
- A borrowed book is due 14 days after the borrowing date.
- Late returns are charged 50 rupees per overdue day.
- A book cannot be borrowed when it is already unavailable.
- Only the member who borrowed a book can return it.

## Project Structure

```text
Library-Management-System/
├── project.py                 # Application, domain classes, CLI, and CSV persistence
├── README.md                  # Project documentation
├── .gitignore                 # Ignored local and generated files
├── data/
│   ├── books.csv              # Book records
│   └── members.csv            # Member records
└── screenshots/               # Application screenshots
```

## Known Limitations

- The application is terminal-based and has no graphical interface.
- It is designed for one local user and does not provide authentication or multi-user access.
- CSV files require the expected headers and valid data formats.
- There are currently no automated unit or integration tests.
- Data changes made during borrowing or returning are saved when the application exits.

## Future Improvements

- Save data immediately after every borrow and return operation.
- Add automated tests for validation, persistence, borrowing, and late fees.
- Separate models, persistence, and command-line interface code into modules.
- Add search and filtering options for books and members.
- Add stronger error handling and clearer recovery for invalid CSV data.
- Add a graphical or web-based interface for multi-user library management.
