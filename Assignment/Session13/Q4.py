# 4.
# <p>Finish 'expense_matrix.py' by building `savings_plan`, a nested list in which the transport and entertainment amounts are cut by 10% (rounded to a whole rupee) and the other columns stay the same, using a nested comprehension with a conditional expression. Print the old and new total for every month. Paste the output as a comment at the end of the file. Constraint: Do not use `append()` or loops outside comprehensions for this step.</p>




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


# 1. Monthly Totals
month_totals = [sum(row) for row in expenses]

print("MONTHLY EXPENSES")

for i in range(6):
    print(months[i], ":", month_totals[i])


# 2. Category-wise Totals
by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

print("\nCATEGORY-WISE TOTALS")

for i in range(4):
    print(categories[i], ":", sum(by_category[i]))


# 3. Expenses Above ₹5000
big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(6)
    for j in range(4)
    if expenses[i][j] > 5000
]

print("\nEXPENSES ABOVE ₹5000")

for item in big_expenses:
    print(item)


# 4. Savings Plan
savings_plan = [
    [
        round(row[c] * 0.90) if c in (1, 3) else row[c]
        for c in range(4)
    ]
    for row in expenses
]

print("\nSAVINGS PLAN")

for i in range(6):
    old_total = sum(expenses[i])
    new_total = sum(savings_plan[i])

    print(months[i])
    print("Old Total:", old_total)
    print("New Total:", new_total)
    print()



