# SMC DataKeeper

DataKeeper is a Python record management and validation application designed
for SMC Corporation of America's warehouse and customer support staff in
Noblesville, Indiana. It tracks pneumatic parts inventory, validates part and
order data, and records distributor orders.

This is a hypothetical academic project. It has no affiliation with SMC, and
all sample data is fictional.

## Features
- Add and validate product records (part number, category, price, stock)
- Save and load data from CSV/database storage
- Error logging to app.log
- Summary reports (in progress)
- Tkinter GUI (planned)

## How to run
python main.py

## Project management
Tasks are tracked on a Trello Kanban board: [paste your Trello URL]

## Status
In progress. Final project for SDEV 220.
## Project structure

## Project structure

```
smc-datakeeper/
├── README.md
├── .gitignore
├── main.py
├── models.py
├── validation.py
├── storage.py
├── report.py
├── tests/
│   └── test_validation.py
└── data/
    └── sample_parts.csv
```
```
## How to run
1. Install Python 3.
2. Run: python main.py
3. Use the menu to view, add, and search parts, create distributor orders, and generate the summary report.

## Run the tests
python -m unittest discover tests

## Files
- main.py: menu and program entry point
- models.py: Product, Distributor, and Order classes
- validation.py: input validation rules
- storage.py: CSV loading and saving
- report.py: summary report generation
- data/sample_parts.csv: sample (fictional) data
- tests/test_validation.py: unit tests

## Project board
Trello: <https://trello.com/b/0ECfb4hJ/smc-datakeeper>
