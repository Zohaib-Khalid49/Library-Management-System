# Library Management System

A simple command-line Library Management System written in Python. The project lets you manage books and members, borrow and return books, and persist records to CSV files.

## Overview

This project is designed as a small local library tracker for a single user running it from the terminal. It stores data in memory while the program runs and writes book/member records to CSV files for persistence.

The core workflow is menu-driven:

- add, update, search, and remove books
- add, search, and remove members
- borrow and return books
- calculate late fees for overdue returns
- save library data to CSV files

## Screenshots

### Main Menu

![Main Menu](./Screenshot%202026-05-03%20000110.png)

### Book and Member Management

![Book Management](./Screenshot%202026-05-03%20000132.png)

![Member Management](./Screenshot%202026-05-03%20000157.png)

### Borrow and Return Flow

![Borrow Flow](./Screenshot%202026-05-03%20000215.png)

![Return Flow](./Screenshot%202026-05-03%20000228.png)

## Features

- Book management with ISBN validation
- Member management with CNIC, email, and phone validation
- Borrowing limit per member
- Due date calculation for borrowed books
- Late fee calculation for overdue returns
- CSV-based persistence using `books.csv` and `members.csv`

## Requirements

- Python 3.8 or later
- Standard library only; no third-party packages are required

## Project Files

- `project.py` - main application file containing the classes, helper functions, CSV persistence, and CLI menu
- `books.csv` - stores saved book records
- `members.csv` - stores saved member records

## How to Run

From the project folder, run:

```powershell
python project.py
```

## Main Menu

When the program starts, it shows the following options:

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

## Data Validation

The program validates several fields before accepting them:

- ISBN format: `000-00-0000000-0` or `0000000000000`
- CNIC format: `00000-0000000-0` or `0000000000000`
- Email format: standard email addresses ending in `.edu`, `.com`, `.net`, `.org`, or `.gov`
- Phone format: Pakistani mobile format such as `03XX-XXXXXXX`
- Publication year: numeric value with 2 to 4 digits

## Borrowing Rules

- A member can borrow up to 5 books
- Borrowed books are assigned a due date 14 days from the borrowing date
- Overdue returns are charged at 50 rupees per day

## CSV Persistence

The project saves data into two CSV files:

- `books.csv`
- `members.csv`

These files are intended to store the current library state between runs.

### Book CSV Columns

- `title`
- `author`
- `isbn_no.`
- `publication_year`
- `category`
- `available`
- `borrower_id`
- `due_date`

### Member CSV Columns

- `name`
- `cnic`
- `email`
- `phone`
- `borrowed_list`

## Notes

- The project is intentionally simple and uses plain classes plus a terminal menu.
- Data is stored locally in CSV files, so it is not multi-user and does not require a database.
- If the CSV files are empty, the program will still open normally and you can add records from the menu.

## Known Limitations

- Single-session terminal tool with no graphical interface or multi-user support.
- CSV files require proper header names to load correctly.
- Minimal error handling; failures are logged to console.

## Suggested Improvements

- Add automatic save after every book/member operation (currently saves after add/update/remove).
- Implement search/filter for browsing books and members.
- Add unit tests for validation, borrowing, and fee calculation.
- Refactor into separate modules (models, persistence, CLI) for better maintainability.
