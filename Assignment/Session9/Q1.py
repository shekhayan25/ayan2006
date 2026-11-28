# 1.
# <p>Create 'canteen_lambdas.py' with a list `menu` of 8 tuples for a fictional college canteen: (item name, price in ₹, is_veg True or False). Write one lambda that takes a menu tuple and returns a tuple of the item name in capitals and its price with 5% GST rounded to 2 decimals. Use `map()` with it and print the results. Hint: `map()` returns an iterator; wrap it in `list()` before printing.</p>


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

gst_calculation = lambda item: (
    item[0].upper(),
    round(item[1] * 1.05, 2)
)

result = list(map(gst_calculation, menu))

print("========== CANTEEN MENU WITH GST ==========")

for item in result:
    print(item)