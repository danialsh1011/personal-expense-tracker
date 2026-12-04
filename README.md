
# Personal Expense Tracker

A command-line application built with Python to manage and track personal expenses.

This project allows users to record, view, edit, delete, and organize their expenses. All expense data is stored locally in a JSON file.

## Features

- **Add Expenses:** Record expenses with price, category, description, and date.
- **View Expenses:** Display all recorded expenses.
- **Calculate Total:** Calculate the total amount of all expenses.
- **Category Summary:** View total spending for each category.
- **Filter Expenses:** Filter expenses by category.
- **Delete Expenses:** Delete an expense with a confirmation step.
- **Edit Expenses:** Update the details of an existing expense.
- **Date Management:** Set a custom date or use the current date by default.
- **Input Validation:** Validate user inputs, including prices and dates.

## Technologies

- Python 3
- JSON
- Pytest
- Git
- GitHub

## Project Structure

```text
personal-expense-tracker/
│
├── main.py
├── test_main.py
├── expenses.json
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12 or later

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/danialsh1011/personal-expense-tracker.git
   ```

2. Navigate to the project directory:

   ```bash
   cd personal-expense-tracker
   ```

### Run the Application

```bash
python main.py
```

## Running Tests

This project uses **pytest** for unit testing.

1. Install pytest:

   ```bash
   python -m pip install pytest
   ```

2. Run the test suite:

   ```bash
   python -m pytest test_main.py -v
   ```

## Data Storage

All expenses are stored locally in `expenses.json`.

Each expense contains the following information:

- **Price:** The amount of money spent.
- **Category:** The expense category.
- **Description:** A short description of the expense.
- **Date:** The date of the transaction in `YYYY-MM-DD` format.

The application uses Python's built-in `json` module to load and save expense data.

## Future Improvements

- Add monthly and yearly expense summaries.
- Improve expense reports and statistics.
- Add data visualization.
- Export expense reports.

## Author

**Danial**

GitHub: [@danialsh1011](https://github.com/danialsh1011)
