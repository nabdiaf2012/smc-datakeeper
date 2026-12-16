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

```## Project structure
smc-datakeeper/
├── README.md
├── .gitignore
├── main.py
├── models.py
├── validation.py
├── storage.py
├── report.py
├── gui.py
├── tests/
│   └── test_validation.py
├── data/
│   └── sample_parts.csv
└── docs/
```
