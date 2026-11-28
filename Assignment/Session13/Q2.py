# 2.
# <p>Add a nested list `by_category` to 'expense_matrix.py' with 4 inner lists, each holding one category's 6 monthly amounts, built with a nested list comprehension. Print each category's name with its total. Hint: The outer comprehension runs over the column numbers `range(4)`, and the inner one picks `row[c]` from every row.</p>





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


# Category-wise nested list
by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

print("\nCATEGORY-WISE TOTALS")

for i in range(4):
    print(categories[i], ":", sum(by_category[i]))
