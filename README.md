# SMC DataKeeper

DataKeeper is a Python record management and validation application designed for SMC Corporation of America's warehouse and customer support staff in Noblesville, Indiana. It tracks pneumatic parts inventory, validates part and order data, and records distributor orders.

This is a hypothetical academic project. It has no affiliation with SMC, and all sample data is fictional.

## Features

- Add and validate product records (part number, category, price, stock)
- Search and view parts
- Create distributor orders, with stock checks to prevent overselling
- Load and save inventory data from a CSV file
- Summary report (inventory value, parts per category, low and out-of-stock parts, orders)
- Error logging to app.log
- Unit tests for validation, orders, and reports

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. From the project folder, run: `python main.py`
4. Use the menu to view, add, and search parts, create distributor orders, and generate the summary report.
5. "No external libraries are required. See requirements.txt."
## Run the tests

```
python -m unittest discover tests
```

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

## Files

- main.py: menu and program entry point
- models.py: Product, Distributor, and Order classes
- validation.py: input validation rules
- storage.py: CSV loading and saving
- report.py: summary report generation
- data/sample_parts.csv: sample (fictional) data
- tests/test_validation.py: unit tests

## Project management

Tasks were tracked on a Trello Kanban board: https://trello.com/b/0ECfb4hJ/smc-datakeeper

## Status

Complete. Individual final project for SDEV 220.
