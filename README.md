# AI engineer roadmap projects

Small projects I am building while learning to become an AI engineer.

## 1.1 Unit converter

A terminal program that converts km to miles, Celsius to Fahrenheit, kilograms to pounds, metres to feet, and litres to US gallons. It shows a message instead of crashing when the input is wrong.

Run it with Python 3:

```
python unit_converter.py
```

What I learned:

- `input()` always returns text, so it must be converted with `int()` or `float()`
- Writing functions that return a result
- Choosing between options with `if`, `elif` and `else`
- Handling wrong input with `try` and `except`

## 1.2 Expense tracker

A terminal program that records expenses and shows the total for each category. Expenses are saved to `expenses.csv` after every entry, so they are still there the next time it runs.

Run it with Python 3:

```
python expense_tracker.py
```

What I learned:

- Using a list of dictionaries to hold records
- Repeating a menu with a `while` loop
- Saving and loading a CSV file, and turning the text amounts back into numbers
- Adding up totals by category with a dictionary
- Handling a missing file with `FileNotFoundError`
