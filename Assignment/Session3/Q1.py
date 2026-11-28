# 1.
# <p>Create 'kirana_bill.py' with three lists of 8 grocery items: `items` (names), `prices` (₹ per unit, such as 49.5 or 112.75) and `qty` (1 to 5). Use `zip()` to loop through all three lists together and print each item with its line amount (price x quantity) rounded to 2 decimals with `round()`. Hint: `zip(items, prices, qty)` gives one tuple per row. Constraint: Do not use `range()` or indexes.</p>



items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Soap"]

prices = [49.5, 42.75, 45.0, 30.0,
          112.75, 85.5, 20.0, 35.0]


qty = [2, 3, 2, 4, 1, 2, 3, 2]

total = 0

print("========== KIRANA BILL ==========")

for item, price, quantity in zip(items, prices, qty):

    amount = round(price * quantity, 2)
    total = total + amount

    print(item, " | Price:", price,
          "| Qty:", quantity,
          "| Amount: ₹", amount)

print("---------------------------------")
print("Total Bill: ₹", round(total, 2))