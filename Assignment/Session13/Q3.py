# 3.
# <p>Build `big_expenses` in 'expense_matrix.py', a flat list of (month name, category name, amount) tuples for every amount above ₹5,000, using one list comprehension with two `for` clauses and an `if`. Print it one tuple per line. Hint: In a comprehension with two `for` clauses, the outer loop is written first.</p>




months = ["January", "February", "March", "April", "May", "June"]

categories = ["Food", "Transport", "Rent Share", "Entertainment"]

expenses = [
    [3000, 1200, 5000, 1500],
    [4500, 1000, 5500, 2000],
    [3500, 1500, 6000, 2500],
    [5000, 1800, 6500, 3000],
    [4000, 1300, 5500, 1800],
    [3200, 1600, 7000, 2200]
]

# Monthly totals
month_totals = [sum(row) for row in expenses]

print("MONTHLY EXPENSES")

for i in range(6):
    print(months[i], ":", month_totals[i])


# Category-wise totals
by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

print("\nCATEGORY-WISE TOTALS")

for i in range(4):
    print(categories[i], ":", sum(by_category[i]))


# Expenses above ₹5000
big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(6)
    for j in range(4)
    if expenses[i][j] > 5000
]

print("\nEXPENSES ABOVE ₹5000")

for item in big_expenses:
    print(item)
