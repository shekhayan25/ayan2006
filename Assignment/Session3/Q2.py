# 2.
# <p>Extend 'kirana_bill.py' to add 5% GST on every line. Build a new list `line_totals` with a loop, where each GST-inclusive line amount is rounded to 2 decimals, and print the bill total and the total GST. Hint: Round each line before adding it to the total, so that the printed lines add up to the printed total.</p>


items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Soap"]

prices = [49.5, 42.75, 45.0, 30.0,
          112.75, 85.5, 20.0, 35.0]

qty = [2, 3, 2, 4, 1, 2, 3, 2]

line_totals = []

total = 0
total_gst = 0

print("========== KIRANA BILL ==========")

for item, price, quantity in zip(items, prices, qty):

    amount = price * quantity
    gst = amount * 5 / 100

    gst_amount = round(amount + gst, 2)
    gst = round(gst_amount - round(amount, 2), 2)

    line_totals.append(gst_amount)

    total = total + gst_amount
    total_gst = total_gst + gst

    print(item, "| Price:", price,
          "| Qty:", quantity,
          "| GST Amount: ₹", gst_amount)

print("---------------------------------")
print("Line Totals:", line_totals)
print("Total GST: ₹", round(total_gst, 2))
print("Total Bill: ₹", round(total, 2))