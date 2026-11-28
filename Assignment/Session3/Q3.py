# 3.
# <p>Add a 'Top 3 costliest items' section to 'kirana_bill.py'. Combine `line_totals` and `items` with `zip()` into a list of (amount, name) tuples, order it from highest to lowest with `sorted()` and `reverse=True`, and print the first three. Hint: Tuples are compared from the first element, so the amount must come first. Constraint: Do not use the `key` argument.</p>


items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Soap"]

prices = [49.5, 42.75, 45.0, 30.0,
          112.75, 85.5, 20.0, 35.0]

qty = [2, 3, 2, 4, 1, 2, 3, 2]

line_totals = []

total = 0
total_gst = 0


for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity
    gst_amount = round(amount + (amount * 5 / 100), 2)

    line_totals.append(gst_amount)

    total = total + gst_amount
    total_gst = total_gst + round(gst_amount - round(amount, 2), 2)

    print(item, "| Amount: ₹", gst_amount)

print("\nTotal GST: ₹", round(total_gst, 2))
print("Total Bill: ₹", round(total, 2))



combined = list(zip(line_totals, items))

sorted_items = sorted(combined, reverse=True)

print("\n===== TOP 3 COSTLIEST ITEMS =====")

for amount, name in sorted_items[:3]:
    print(name, ": ₹", amount)