# 1.
# <p>Create 'expense_matrix.py' with a nested list `expenses` of 6 rows (January to June) and 4 columns (food, transport, rent share, entertainment), with every amount between ₹500 and ₹15,000. Use a list comprehension to build `month_totals`, one total per row, and print each month with its total. Hint: `[sum(row) for row in expenses]`; `sum()` adds up the numbers in a list.</p>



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

month_totals = [sum(row) for row in expenses]

print("MONTHLY EXPENSES")

for i in range(6):
    print(months[i], ":", month_totals[i])
