# 2.
# <p>Add a lambda to 'canteen_lambdas.py' that is `True` only for vegetarian items priced at ₹60 or less. Use it with `filter()` on `menu` and print the items that remain. Make sure at least 3 items pass and at least 3 fail the test. Hint: `filter()` also returns an iterator, so convert it with `list()`.</p>




menu = [
    ("Burger", 80, True),
    ("Pizza", 120, True),
    ("Sandwich", 50, True),
    ("French Fries", 60, True),
    ("Cold Coffee", 90, False),
    ("Samosa", 20, True),
    ("Pasta", 100, True),
    ("Roll", 20, False)
]

veg_items = lambda item: item[2] == True and item[1] <= 60

result = list(filter(veg_items, menu))

print("========== VEGETARIAN ITEMS UNDER ₹60 ==========")

for item in result:
    print(item)